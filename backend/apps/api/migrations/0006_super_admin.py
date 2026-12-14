from django.db import migrations, models


def promote_admin(apps, schema_editor):
    UserAccount = apps.get_model("api", "UserAccount")
    UserAccount.objects.filter(username="admin").update(
        full_name="Super Admin",
        user_type="super_admin",
        is_active=True,
    )


class Migration(migrations.Migration):
    dependencies = [
        ("api", "0005_seed_admin"),
    ]

    operations = [
        migrations.AlterField(
            model_name="useraccount",
            name="user_type",
            field=models.CharField(
                choices=[
                    ("super_admin", "Super Admin"),
                    ("admin", "Admin"),
                    ("entry_user", "Entry User"),
                    ("user", "User"),
                ],
                default="user",
                max_length=20,
            ),
        ),
        migrations.RunPython(promote_admin, migrations.RunPython.noop),
    ]
