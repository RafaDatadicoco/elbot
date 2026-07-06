from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    AuditLog,
    Bot,
    BotAssignment,
    BotUserAccess,
    ClientAccount,
    ClientUserMembership,
    CustomUser,
)


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ("email", "role", "is_active", "date_joined")
    list_filter = ("role", "is_active")
    search_fields = ("email", "first_name")
    ordering = ("-date_joined",)
    fieldsets = UserAdmin.fieldsets + (
        ("Rol & Acceso", {"fields": ("role", "accepted_terms")}),
    )


@admin.register(ClientAccount)
class ClientAccountAdmin(admin.ModelAdmin):
    list_display = ("nombre_cliente", "contacto_principal_email", "estado", "created_at")
    search_fields = ("nombre_cliente", "contacto_principal_email")


@admin.register(Bot)
class BotAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "channel_type", "provider", "external_phone_number_id", "created_at")
    search_fields = ("name", "bot_external_id", "external_phone_number_id")
    list_filter = ("status", "channel_type", "provider")


@admin.register(BotAssignment)
class BotAssignmentAdmin(admin.ModelAdmin):
    list_display = ("bot", "client_account", "is_active", "assigned_at", "revoked_at")
    list_filter = ("is_active",)
    raw_id_fields = ("bot", "client_account", "assigned_by_user")


@admin.register(ClientUserMembership)
class ClientUserMembershipAdmin(admin.ModelAdmin):
    list_display = ("user", "client_account", "rol_en_cliente")
    search_fields = ("user__email",)
    raw_id_fields = ("user", "client_account")


@admin.register(BotUserAccess)
class BotUserAccessAdmin(admin.ModelAdmin):
    list_display = ("user", "bot", "is_active", "granted_by", "granted_at")
    list_filter = ("is_active", "bot")
    search_fields = ("user__email", "bot__name")
    raw_id_fields = ("user", "bot", "granted_by")

    def save_model(self, request, obj, form, change):
        if not change:
            obj.granted_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("actor", "action", "target_type", "target_id", "created_at")
    list_filter = ("action", "target_type")
    readonly_fields = ("created_at",)
