from django.contrib.auth.hashers import make_password
from django.db import migrations


def seed_admin(apps, schema_editor):
    UserAccount = apps.get_model("api", "UserAccount")
    if not UserAccount.objects.filter(username="admin").exists():
        UserAccount.objects.create(
            full_name="Super Admin",
            username="admin",
            password=make_password("1"),
            user_type="admin",
            is_active=True,
        )


class Migration(migrations.Migration):
    dependencies = [
        ("api", "0004_useraccount"),
    ]

    operations = [migrations.RunPython(seed_admin, migrations.RunPython.noop)]
