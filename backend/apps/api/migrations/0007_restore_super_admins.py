from django.contrib.auth.hashers import make_password
from django.db import migrations

PROTECTED_ACCOUNTS = [
    {"username": "admin", "full_name": "Super Admin", "password": "1"},
    {"username": "najmus", "full_name": "Najmus", "password": "36963"},
]


def restore_protected_accounts(apps, schema_editor):
    UserAccount = apps.get_model("api", "UserAccount")
    for item in PROTECTED_ACCOUNTS:
        obj = UserAccount.objects.filter(username=item["username"]).first()
        if obj is None:
            UserAccount.objects.create(
                full_name=item["full_name"],
                username=item["username"],
                password=make_password(item["password"]),
                user_type="super_admin",
                is_active=True,
            )
            continue
        obj.full_name = item["full_name"]
        obj.password = make_password(item["password"])
        obj.user_type = "super_admin"
        obj.is_active = True
        obj.save(update_fields=["full_name", "password", "user_type", "is_active", "updated_at"])


class Migration(migrations.Migration):
    dependencies = [
        ("api", "0006_super_admin"),
    ]

    operations = [migrations.RunPython(restore_protected_accounts, migrations.RunPython.noop)]
