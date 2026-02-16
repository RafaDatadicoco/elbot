from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from core.models import (
    Bot,
    BotAssignment,
    ClientUserMembership,
)


@login_required
def client_dashboard(request):
    """
    CU-03 – Dashboard Cliente (solo visualización)
    - Lista bots asignados al ClientAccount del usuario (si existe)
    - Si no hay bots, el template muestra estado vacío
    """

    if request.user.role != "CLIENT":
        return HttpResponseForbidden("No tienes permisos para acceder a este dashboard.")

    # 1) Obtener el ClientAccount asociado a este usuario (vía membership)
    membership = ClientUserMembership.objects.filter(user=request.user).select_related("client_account").first()

    if not membership:
        # No pertenece a ningún cliente => dashboard vacío
        return render(request, "core/client_dashboard.html", {"bots": []})

    client_account = membership.client_account

    # 2) Obtener bots asignados activos a ese client_account
    bots = (
        Bot.objects.filter(
            botassignment__client_account=client_account,
            botassignment__is_active=True,
            botassignment__revoked_at__isnull=True,
        )
        .distinct()
        .order_by("-created_at")
    )

    return render(request, "core/client_dashboard.html", {"bots": bots})


@login_required
def bot_detail(request, bot_id):
    """
    CU-04 – Detalle del bot
    Solo accesible si el bot está asignado al ClientAccount del usuario.
    """

    if request.user.role != "CLIENT":
        return HttpResponseForbidden("No autorizado.")

    membership = ClientUserMembership.objects.filter(user=request.user).select_related("client_account").first()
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

    return render(request, "core/bot_detail.html", {"bot": bot})