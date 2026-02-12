from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class ClientAccount(models.Model):
    id = models.AutoField(primary_key=True)
    nombre_cliente = models.CharField(max_length=100)
    contacto_principal_email = models.EmailField()
    estado = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Role(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=60)


class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ("CLIENT", "Cliente"),
        ("ADMIN", "Admin"),
        ("DEV", "Developer"),
    )

    # Usamos username como opcional y el login por email
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="CLIENT")
    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []  # email ya es el USERNAME_FIELD

    def __str__(self):
        return f"{self.email} ({self.role})"


class ClientUserMembership(models.Model):
    id = models.AutoField(primary_key=True)

    client_account = models.ForeignKey(
        ClientAccount, on_delete=models.CASCADE, db_column="client_account_id"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        db_column="user_id"
    )

    rol_en_cliente = models.CharField(max_length=60)

    class Meta:
        unique_together = ("client_account", "user")


class Bot(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=120)
    description = models.TextField()
    bot_external_id = models.CharField(max_length=120)
    status = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True)

    # (Opcional si quieres reflejar la relación directa ClientAccount 1 --- 0..1 Bot)
    # Si el diagrama pretende esa relación como real en BD:
    # client_account = models.OneToOneField(
    #     ClientAccount, on_delete=models.SET_NULL, null=True, blank=True, db_column="client_account_id"
    # )


class BotAssignment(models.Model):
    id = models.AutoField(primary_key=True)

    client_account = models.ForeignKey(
        ClientAccount, on_delete=models.CASCADE, db_column="client_account_id"
    )

    bot = models.ForeignKey(
        Bot, on_delete=models.CASCADE, db_column="bot_id"
    )

    assigned_by_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="assigned_by_user_id"
    )

    assigned_at = models.DateTimeField()
    revoked_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)


class EndUser(models.Model):
    id = models.AutoField(primary_key=True)
    external_id = models.CharField(max_length=120)
    display_name = models.CharField(max_length=120)
    channel_type = models.CharField(max_length=40)
    metadata = models.JSONField()


class Conversation(models.Model):
    id = models.AutoField(primary_key=True)

    # Bot 1 --- * Conversation
    bot = models.ForeignKey(Bot, on_delete=models.CASCADE)

    # EndUser 1 --- * Conversation
    end_user = models.ForeignKey(EndUser, on_delete=models.CASCADE)

    status = models.CharField(max_length=40)
    started_at = models.DateTimeField()
    last_activity_at = models.DateTimeField()


class Message(models.Model):
    id = models.AutoField(primary_key=True)

    # Conversation 1 --- * Message
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE)

    # User (0..1) --- * Message  (sent_by en el diagrama)
    sent_by_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="sent_by_user_id"
    )

    direction = models.CharField(max_length=20)
    sent_by_type = models.CharField(max_length=20)
    content = models.TextField()
    created_at = models.DateTimeField()
    delivery_status = models.CharField(max_length=40)
    error_code = models.CharField(max_length=80)


class MessageLog(models.Model):
    id = models.AutoField(primary_key=True)

    # Message 0..1 --- * MessageLog  (nullable según el diagrama)
    message = models.ForeignKey(
        Message, on_delete=models.SET_NULL, null=True, blank=True
    )

    event_type = models.CharField(max_length=60)
    payload = models.JSONField()
    created_at = models.DateTimeField()


class AuditLog(models.Model):
    id = models.AutoField(primary_key=True)

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    action = models.CharField(max_length=80)
    target_type = models.CharField(max_length=80)
    target_id = models.IntegerField()
    details = models.JSONField()
    created_at = models.DateTimeField()


class ErrorLog(models.Model):
    id = models.AutoField(primary_key=True)

    # Conversation 0..1 --- * ErrorLog  (nullable según el diagrama)
    conversation = models.ForeignKey(
        Conversation, on_delete=models.SET_NULL, null=True, blank=True
    )

    # Message 0..1 --- * ErrorLog (tu diagrama muestra conexión desde Message)
    message = models.ForeignKey(
        Message, on_delete=models.SET_NULL, null=True, blank=True
    )

    source = models.CharField(max_length=80)
    severity = models.CharField(max_length=30)
    error_message = models.TextField()
    stacktrace = models.TextField()
    payload = models.JSONField()
    created_at = models.DateTimeField()
    resolved_at = models.DateTimeField(null=True, blank=True)