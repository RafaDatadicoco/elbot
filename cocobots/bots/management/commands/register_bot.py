"""
Management command to register a bot and assign it to a client account.

Usage:
    python manage.py register_bot \
        --name "Bot Name" \
        --external-id "tenant_id_from_convex" \
        --phone-number-id "whatsapp_phone_number_id" \
        --client-id 1 \
        [--description "..."] \
        [--workflow-id "n8n_workflow_id"] \
        [--webhook-url "https://..."] \
        [--status ACTIVE]

List existing bots and clients:
    python manage.py register_bot --list
"""

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from core.models import Bot, BotAssignment, ClientAccount


class Command(BaseCommand):
    help = "Register a new bot and assign it to a client account"

    def add_arguments(self, parser):
        parser.add_argument("--list", action="store_true", help="List existing bots and clients")
        parser.add_argument("--name", type=str)
        parser.add_argument("--external-id", type=str, dest="external_id",
                            help="tenantId from Convex / Kronvy")
        parser.add_argument("--phone-number-id", type=str, dest="phone_number_id",
                            help="WhatsApp Business phone number ID")
        parser.add_argument("--client-id", type=int, dest="client_id")
        parser.add_argument("--description", type=str, default="")
        parser.add_argument("--workflow-id", type=str, dest="workflow_id", default="")
        parser.add_argument("--webhook-url", type=str, dest="webhook_url", default="")
        parser.add_argument("--status", type=str, default="ACTIVE")

    def handle(self, *args, **options):
        if options["list"]:
            self._list()
            return

        # Validate required args
        for field in ("name", "external_id", "phone_number_id", "client_id"):
            if not options.get(field):
                raise CommandError(f"--{field.replace('_', '-')} is required")

        client = ClientAccount.objects.filter(id=options["client_id"]).first()
        if not client:
            raise CommandError(f"ClientAccount id={options['client_id']} not found. Run --list to see available clients.")

        # Idempotent: update if external_id already exists
        bot, created = Bot.objects.update_or_create(
            bot_external_id=options["external_id"],
            defaults={
                "name": options["name"],
                "description": options["description"],
                "status": options["status"],
                "channel_type": "whatsapp",
                "provider": "n8n",
                "n8n_workflow_id": options["workflow_id"],
                "n8n_webhook_url": options["webhook_url"],
                "external_phone_number_id": options["phone_number_id"],
            },
        )

        action = "Created" if created else "Updated"
        self.stdout.write(self.style.SUCCESS(f"{action} bot: id={bot.id} name={bot.name!r} external_id={bot.bot_external_id!r}"))

        # Assign to client (idempotent)
        assignment, assign_created = BotAssignment.objects.get_or_create(
            bot=bot,
            client_account=client,
            defaults={
                "assigned_at": timezone.now(),
                "is_active": True,
            },
        )

        if not assign_created and not assignment.is_active:
            assignment.is_active = True
            assignment.revoked_at = None
            assignment.save(update_fields=["is_active", "revoked_at"])
            self.stdout.write(self.style.SUCCESS(f"Re-activated assignment to client: {client.nombre_cliente!r}"))
        elif assign_created:
            self.stdout.write(self.style.SUCCESS(f"Assigned to client: {client.nombre_cliente!r} (id={client.id})"))
        else:
            self.stdout.write(f"Assignment already active for client: {client.nombre_cliente!r}")

        self.stdout.write("")
        self.stdout.write(f"  Bot DB id      : {bot.id}")
        self.stdout.write(f"  external_id    : {bot.bot_external_id}")
        self.stdout.write(f"  phone_number_id: {bot.external_phone_number_id}")
        self.stdout.write(f"  status         : {bot.status}")

    def _list(self):
        self.stdout.write("\n=== Bots ===")
        for b in Bot.objects.order_by("id"):
            self.stdout.write(f"  id={b.id}  name={b.name!r}  external_id={b.bot_external_id!r}  phone={b.external_phone_number_id!r}  status={b.status}")

        self.stdout.write("\n=== ClientAccounts ===")
        for c in ClientAccount.objects.order_by("id"):
            self.stdout.write(f"  id={c.id}  name={c.nombre_cliente!r}")
        self.stdout.write("")
