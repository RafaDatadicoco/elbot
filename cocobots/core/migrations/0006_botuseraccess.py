from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0005_whatsapp_integration_fields"),
    ]

    operations = [
        migrations.CreateModel(
            name="BotUserAccess",
            fields=[
                ("id", models.AutoField(primary_key=True, serialize=False)),
                (
                    "granted_at",
                    models.DateTimeField(auto_now_add=True),
                ),
                ("is_active", models.BooleanField(default=True)),
                (
                    "bot",
                    models.ForeignKey(
                        db_column="bot_id",
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="user_accesses",
                        to="core.bot",
                    ),
                ),
                (
                    "granted_by",
                    models.ForeignKey(
                        blank=True,
                        db_column="granted_by_user_id",
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="bot_accesses_granted",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
                (
                    "user",
                    models.ForeignKey(
                        db_column="user_id",
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="bot_accesses",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "verbose_name": "Bot User Access",
                "verbose_name_plural": "Bot User Accesses",
            },
        ),
        migrations.AlterUniqueTogether(
            name="botuseraccess",
            unique_together={("user", "bot")},
        ),
    ]
