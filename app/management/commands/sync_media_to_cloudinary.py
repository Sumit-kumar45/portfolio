from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand, CommandError
from django.core.files.storage import default_storage

from app.models import Project


class Command(BaseCommand):
    help = "Upload existing local project images to the configured Cloudinary media storage."

    def add_arguments(self, parser):
        parser.add_argument(
            "--noinput",
            action="store_true",
            help="Do not ask for confirmation.",
        )

    def handle(self, *args, **options):
        if not getattr(settings, "CLOUDINARY_URL", ""):
            raise CommandError(
                "CLOUDINARY_URL is not configured. Add it to the environment before syncing media."
            )

        names = list(
            Project.objects.exclude(image="").values_list("image", flat=True)
        )
        local_media_root = Path(settings.MEDIA_ROOT)
        uploaded = 0
        missing = []

        for name in names:
            source = local_media_root / name
            if not source.is_file():
                missing.append(name)
                self.stderr.write(self.style.WARNING(f"Local file not found: {name}"))
                continue

            if default_storage.exists(name):
                self.stdout.write(f"Already in Cloudinary: {name}")
                continue

            with source.open("rb") as source_file:
                saved_name = default_storage.save(name, File(source_file))
            uploaded += 1
            self.stdout.write(self.style.SUCCESS(f"Uploaded {name} as {saved_name}"))

        self.stdout.write(
            self.style.SUCCESS(
                f"Media sync complete: {uploaded} uploaded, "
                f"{len(names) - uploaded - len(missing)} already present, "
                f"{len(missing)} missing locally."
            )
        )
