from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from core.models import Bot, ClientAccount, ClientUserMembership, Conversation, Message

from .forms import MessageForm


OPEN_CONVERSATION_STATUSES = {"OPEN", "ABIERTA", "ACTIVE"}
ALLOWED_USER_MANAGEMENT_EMAILS = {
    "frederick@datadicoco.com",
    "mafe@datadicoco.com",
}


def _user_membership(user):
    return (
        ClientUserMembership.objects.filter(user=user)
        .select_related("client_account")
        .first()
    )


def _accessible_bots(user):
    if user.role in {"ADMIN", "DEV"}:
        return Bot.objects.all()

    membership = _user_membership(user)
    if not membership:
        return Bot.objects.none()

    return Bot.objects.filter(
        botassignment__client_account=membership.client_account,
        botassignment__is_active=True,
        botassignment__revoked_at__isnull=True,
    ).distinct()


def _accessible_conversation_queryset(user):
    bots = _accessible_bots(user)
    return Conversation.objects.filter(bot__in=bots).select_related("bot", "end_user")


def _conversation_is_open(conversation):
    status = (conversation.status or "").upper()
    return status in OPEN_CONVERSATION_STATUSES


def _build_dashboard_context(user):
    bots = _accessible_bots(user).order_by("-created_at")
    conversations = (
        _accessible_conversation_queryset(user)
        .order_by("-last_activity_at", "-started_at")[:5]
    )

    membership = _user_membership(user)
    client_account = membership.client_account if membership else None

    context = {
        "bots": bots,
        "recent_conversations": conversations,
        "role": user.role,
        "client_account": client_account,
        "stats": {
            "bots": bots.count(),
            "conversations": _accessible_conversation_queryset(user).count(),
            "clients": ClientAccount.objects.count() if user.role in {"ADMIN", "DEV"} else 1,
            "messages": Message.objects.filter(conversation__in=_accessible_conversation_queryset(user)).count(),
        },
        "can_manage_users": user.email.lower() in ALLOWED_USER_MANAGEMENT_EMAILS,
        "can_manage_clients": user.role in {"ADMIN", "DEV"},
    }
    return context


@login_required
def dashboard(request):
    return render(request, "bots/dashboard.html", _build_dashboard_context(request.user))


@login_required
def bot_detail(request, bot_id):
    bot = get_object_or_404(_accessible_bots(request.user), id=bot_id)
    conversations = (
        _accessible_conversation_queryset(request.user)
        .filter(bot=bot)
        .order_by("-last_activity_at", "-started_at")
    )

    return render(
        request,
        "bots/bot_detail.html",
        {
            "bot": bot,
            "conversations": conversations,
            "role": request.user.role,
        },
    )


@login_required
def conversation_detail(request, conversation_id):
    conversation = get_object_or_404(
        _accessible_conversation_queryset(request.user),
        id=conversation_id,
    )
    messages = conversation.message_set.select_related("sent_by_user").order_by("created_at", "id")
    can_send_message = request.user.can_send_messages()
    is_open = _conversation_is_open(conversation)
    form = MessageForm(request.POST or None)

    if request.method == "POST":
        if not can_send_message:
            return HttpResponseForbidden("No tienes permisos para enviar mensajes.")
        if not is_open:
            return HttpResponseForbidden("La conversacion esta cerrada.")
        if form.is_valid():
            Message.objects.create(
                conversation=conversation,
                sent_by_user=request.user,
                direction="outbound",
                sent_by_type=request.user.role.lower(),
                content=form.cleaned_data["content"],
                created_at=timezone.now(),
                delivery_status="pending",
                error_code="",
            )
            conversation.last_activity_at = timezone.now()
            conversation.save(update_fields=["last_activity_at"])
            return redirect("bots:conversation_detail", conversation_id=conversation.id)

    return render(
        request,
        "bots/conversation_detail.html",
        {
            "conversation": conversation,
            "bot": conversation.bot,
            "messages": messages,
            "form": form,
            "can_send_message": can_send_message,
            "conversation_is_open": is_open,
            "role": request.user.role,
        },
    )
