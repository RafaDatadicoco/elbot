from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from core.models import (
    Bot,
    BotAssignment,
    ClientAccount,
    ClientUserMembership,
    Conversation,
    CustomUser,
    EndUser,
    Message,
)


class ConversationAccessTests(TestCase):
    def setUp(self):
        self.client_user = CustomUser.objects.create_user(
            username="client@example.com",
            email="client@example.com",
            password="ClaveSegura123!",
            role="CLIENT",
            accepted_terms=True,
        )
        self.admin_user = CustomUser.objects.create_user(
            username="admin@example.com",
            email="admin@example.com",
            password="ClaveSegura123!",
            role="ADMIN",
        )
        self.client_account = ClientAccount.objects.create(
            nombre_cliente="Cliente Uno",
            contacto_principal_email="client@example.com",
        )
        ClientUserMembership.objects.create(
            client_account=self.client_account,
            user=self.client_user,
            rol_en_cliente="OWNER",
        )
        self.bot = Bot.objects.create(
            name="Bot ventas",
            description="Bot de prueba",
            bot_external_id="bot-1",
            status="ACTIVE",
        )
        BotAssignment.objects.create(
            client_account=self.client_account,
            bot=self.bot,
            assigned_by_user=self.admin_user,
            assigned_at=timezone.now(),
            is_active=True,
        )
        self.end_user = EndUser.objects.create(
            external_id="lead-1",
            display_name="Lead Uno",
            channel_type="whatsapp",
            metadata={"phone": "+57"},
        )
        self.conversation = Conversation.objects.create(
            bot=self.bot,
            end_user=self.end_user,
            status="OPEN",
            started_at=timezone.now(),
            last_activity_at=timezone.now(),
        )

    def test_client_can_send_message_to_open_conversation(self):
        self.client.force_login(self.client_user)

        response = self.client.post(
            reverse("bots:conversation_detail", args=[self.conversation.id]),
            {"content": "Hola desde la plataforma"},
        )

        self.assertRedirects(
            response,
            reverse("bots:conversation_detail", args=[self.conversation.id]),
        )
        self.assertEqual(Message.objects.count(), 1)

    def test_admin_cannot_send_message(self):
        self.client.force_login(self.admin_user)

        response = self.client.post(
            reverse("bots:conversation_detail", args=[self.conversation.id]),
            {"content": "No deberia salir"},
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(Message.objects.count(), 0)
