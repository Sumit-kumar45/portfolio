import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create the initial Django admin account from temporary environment variables."

    def add_arguments(self, parser):
        parser.add_argument(
            "--optional",
            action="store_true",
            help="Skip successfully when the bootstrap credentials are not configured.",
        )

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "").strip()
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "")
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "").strip()

        if not username or not password:
            if options["optional"]:
                self.stdout.write("Admin bootstrap credentials not set; skipping.")
                return
            raise CommandError(
                "Set DJANGO_SUPERUSER_USERNAME and DJANGO_SUPERUSER_PASSWORD "
                "to create the first admin account."
            )

        User = get_user_model()
        user = User.objects.filter(username=username).first()

        if user:
            if not (user.is_staff and user.is_superuser):
                raise CommandError(
                    f"Account {username!r} already exists but is not a superuser. "
                    "Choose a different username or review the account manually."
                )
            self.stdout.write(f"Admin account {username!r} already exists; unchanged.")
            return

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )
        self.stdout.write(self.style.SUCCESS(f"Created Django admin account {username!r}."))
