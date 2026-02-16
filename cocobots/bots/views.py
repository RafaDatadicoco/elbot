from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from core.models import Bot, ClientUserMembership


@login_required
def dashboard(request):
    """
    Dashboard de bots:
    - CLIENT: ve bots asignados a su ClientAccount (si no tiene, estado vacío)
    - ADMIN: ve todos los bots
    - (DEV): por ahora no permitido (ajusta si quieres)
    """

    role = getattr(request.user, "role", None)

    # ✅ ADMIN: ve todos los bots
    if role == "ADMIN" or role == "DEV":
        bots = Bot.objects.all().order_by("-created_at")
        return render(request, "selectBot.html", {"bots": bots})

    # ✅ CLIENT: ve solo bots asignados a su client_account
    if role == "CLIENT":
        membership = (
            ClientUserMembership.objects
            .filter(user=request.user)
            .select_related("client_account")
            .first()
        )

        if not membership:
            # No tiene client_account asociado => vacío
            return render(request, "selectBot.html", {"bots": []})

        client_account = membership.client_account

        bots = (
            Bot.objects.filter(
                botassignment__client_account=client_account,
                botassignment__is_active=True,
                botassignment__revoked_at__isnull=True,
            )
            .distinct()
            .order_by("-created_at")
        )

        return render(request, "selectBot.html", {"bots": bots})

    # 🚫 Otros roles (DEV u otros)
    return HttpResponseForbidden("No tienes permisos para ver este dashboard.")


@login_required
def bot_detail(request, bot_id):
    """
    Detalle del bot:
    - ADMIN: puede ver cualquiera
    - CLIENT: solo si está asignado a su client_account
    """

    role = getattr(request.user, "role", None)

    if role == "ADMIN":
        bot = get_object_or_404(Bot, id=bot_id)
        return render(request, "selectBot.html", {"bot": bot})

    if role == "CLIENT":
        membership = (
            ClientUserMembership.objects
            .filter(user=request.user)
            .select_related("client_account")
            .first()
        )
        if not membership:
            return HttpResponseForbidden("No tienes un cliente asociado.")

        client_account = membership.client_account

        bot = get_object_or_404(
            Bot.objects.filter(
                id=bot_id,
                botassignment__client_account=client_account,
                botassignment__is_active=True,
                botassignment__revoked_at__isnull=True,
            ).distinct()
        )

        return render(request, "selectBot.html", {"bot": bot})

    return HttpResponseForbidden("No autorizado.")