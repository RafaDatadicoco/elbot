from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from core.models import Bot, BotAssignment, BotUserAccess, ClientAccount, ClientUserMembership

from .forms import BotManagementForm, UserManagementForm

User = get_user_model()


def _ensure_dev(user):
    return user.is_authenticated and user.role == "DEV"


def _ensure_admin_or_dev(user):
    return user.is_authenticated and user.role in {"ADMIN", "DEV"}


@login_required
def user_management(request):
    if not _ensure_dev(request.user):
        return HttpResponseForbidden("No tienes permisos para administrar usuarios.")

    form = UserManagementForm()

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "create_user":
            form = UserManagementForm(request.POST)
            if form.is_valid():
                _create_user_from_form(form, granted_by=request.user)
                messages.success(request, "Usuario creado correctamente.")
                return redirect("team:user_management")
        elif action == "update_user":
            user = get_object_or_404(User, id=request.POST.get("user_id"))
            new_role = request.POST.get("role")
            is_active = request.POST.get("is_active") == "on"

            if user == request.user and (new_role != "DEV" or not is_active):
                messages.error(request, "No puedes quitarte tu propio acceso DEV ni desactivarte.")
            else:
                user.role = new_role
                user.is_active = is_active
                user.save(update_fields=["role", "is_active"])
                messages.success(request, "Usuario actualizado correctamente.")
            return redirect("team:user_management")

    users = User.objects.all().order_by("-date_joined", "-id")
    client_memberships = {
        membership.user_id: membership.client_account_id
        for membership in ClientUserMembership.objects.select_related("client_account")
    }
    user_rows = [
        {
            "user": user,
            "client_account_id": client_memberships.get(user.id),
        }
        for user in users
    ]
    return render(
        request,
        "team/user_management.html",
        {
            "form": form,
            "user_rows": user_rows,
            "role_choices": User.ROLE_CHOICES,
        },
    )


@login_required
def bot_list(request):
    if not _ensure_admin_or_dev(request.user):
        return HttpResponseForbidden("No tienes permisos para administrar bots.")

    form = BotManagementForm()

    if request.method == "POST":
        form = BotManagementForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Bot creado correctamente.")
            return redirect("team:bot_list")

    bots = Bot.objects.all().order_by("-created_at", "-id")
    return render(
        request,
        "team/bot_list.html",
        {
            "form": form,
            "bots": bots,
        },
    )


@login_required
def client_list(request):
    if not _ensure_admin_or_dev(request.user):
        return HttpResponseForbidden("No tienes permisos para administrar clientes.")

    clients = (
        ClientAccount.objects.all()
        .order_by("-created_at", "-id")
    )
    client_rows = []
    for client in clients:
        active_assignments = BotAssignment.objects.filter(
            client_account=client,
            is_active=True,
            revoked_at__isnull=True,
        )
        client_rows.append(
            {
                "client": client,
                "bot_count": active_assignments.count(),
                "user_count": ClientUserMembership.objects.filter(client_account=client).count(),
            }
        )

    return render(
        request,
        "team/client_list.html",
        {"client_rows": client_rows},
    )


@login_required
def client_detail(request, client_id):
    if not _ensure_admin_or_dev(request.user):
        return HttpResponseForbidden("No tienes permisos para administrar clientes.")

    client_account = get_object_or_404(ClientAccount, id=client_id)

    if request.method == "POST":
        action = request.POST.get("action")

        # --- Acciones sobre BotAssignment (cliente → bot) ---
        if action in {"assign_bot", "remove_bot"}:
            bot = get_object_or_404(Bot, id=request.POST.get("bot_id"))

            if action == "assign_bot":
                assignment = BotAssignment.objects.filter(
                    client_account=client_account,
                    bot=bot,
                ).order_by("-assigned_at", "-id").first()

                if assignment and assignment.is_active and assignment.revoked_at is None:
                    messages.info(request, "Ese bot ya estaba asignado a este cliente.")
                else:
                    if assignment:
                        assignment.is_active = True
                        assignment.revoked_at = None
                        assignment.assigned_by_user = request.user
                        assignment.assigned_at = assignment.assigned_at or timezone.now()
                        assignment.save(
                            update_fields=[
                                "is_active",
                                "revoked_at",
                                "assigned_by_user",
                                "assigned_at",
                            ]
                        )
                    else:
                        BotAssignment.objects.create(
                            client_account=client_account,
                            bot=bot,
                            assigned_by_user=request.user,
                            assigned_at=timezone.now(),
                            is_active=True,
                        )
                    messages.success(request, "Bot asignado correctamente.")

            elif action == "remove_bot":
                assignment = get_object_or_404(
                    BotAssignment,
                    client_account=client_account,
                    bot=bot,
                    is_active=True,
                    revoked_at__isnull=True,
                )
                assignment.is_active = False
                assignment.revoked_at = timezone.now()
                assignment.save(update_fields=["is_active", "revoked_at"])
                messages.success(request, "Bot removido correctamente.")

        # --- Acciones sobre BotUserAccess (usuario → bot) ---
        elif action in {"grant_user_bot", "revoke_user_bot"}:
            bot = get_object_or_404(Bot, id=request.POST.get("bot_id"))
            target_user = get_object_or_404(
                User,
                id=request.POST.get("user_id"),
            )

            if action == "grant_user_bot":
                access, created = BotUserAccess.objects.get_or_create(
                    user=target_user,
                    bot=bot,
                    defaults={"granted_by": request.user, "is_active": True},
                )
                if not created and not access.is_active:
                    access.is_active = True
                    access.granted_by = request.user
                    access.save(update_fields=["is_active", "granted_by"])
                messages.success(
                    request,
                    f"Acceso al bot «{bot.name}» concedido a {target_user.email}.",
                )

            elif action == "revoke_user_bot":
                access = BotUserAccess.objects.filter(
                    user=target_user, bot=bot, is_active=True
                ).first()
                if access:
                    access.is_active = False
                    access.save(update_fields=["is_active"])
                    messages.success(
                        request,
                        f"Acceso al bot «{bot.name}» revocado para {target_user.email}.",
                    )

        return redirect("team:client_detail", client_id=client_account.id)

    active_assignments = (
        BotAssignment.objects.filter(
            client_account=client_account,
            is_active=True,
            revoked_at__isnull=True,
        )
        .select_related("bot", "assigned_by_user")
        .order_by("-assigned_at", "-id")
    )
    assigned_bot_ids = list(active_assignments.values_list("bot_id", flat=True))
    assigned_bots = Bot.objects.filter(id__in=assigned_bot_ids).order_by("name")
    available_bots = Bot.objects.exclude(id__in=assigned_bot_ids).order_by("name")
    memberships = (
        ClientUserMembership.objects.filter(client_account=client_account)
        .select_related("user")
        .order_by("user__email")
    )

    # Para cada membro, quais bots (dos atribuídos ao cliente) ele tem/não tem acesso
    user_bot_rows = []
    for membership in memberships:
        granted_bot_ids = set(
            BotUserAccess.objects.filter(
                user=membership.user,
                bot__in=assigned_bots,
                is_active=True,
            ).values_list("bot_id", flat=True)
        )
        user_bot_rows.append({
            "membership": membership,
            "bot_access": [
                {
                    "bot": bot,
                    "has_access": bot.id in granted_bot_ids,
                }
                for bot in assigned_bots
            ],
        })

    return render(
        request,
        "team/client_detail.html",
        {
            "client_account": client_account,
            "active_assignments": active_assignments,
            "available_bots": available_bots,
            "assigned_bots": assigned_bots,
            "memberships": memberships,
            "user_bot_rows": user_bot_rows,
        },
    )


def _create_user_from_form(form, granted_by=None):
    nombre = form.cleaned_data["nombre"]
    email = form.cleaned_data["email"]
    password = form.cleaned_data["password"]
    role = form.cleaned_data["role"]
    is_active = form.cleaned_data["is_active"]
    selected_bots = form.cleaned_data.get("bots", [])

    with transaction.atomic():
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=nombre,
            role=role,
            is_active=is_active,
        )

        if role == "CLIENT":
            client_account = ClientAccount.objects.create(
                nombre_cliente=nombre,
                contacto_principal_email=email,
                estado=is_active,
            )
            ClientUserMembership.objects.create(
                client_account=client_account,
                user=user,
                rol_en_cliente="OWNER",
            )

            # Conceder acesso apenas aos bots selecionados
            for bot in selected_bots:
                BotUserAccess.objects.create(
                    user=user,
                    bot=bot,
                    granted_by=granted_by,
                    is_active=True,
                )

    return user