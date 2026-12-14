from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand, CommandError
from django.core.files.storage import default_storage

from app.models import Project


class Command(BaseCommand):
    help = "Upload repository-backed project images to Supabase Storage."

    def add_arguments(self, parser):
        parser.add_argument(
            "--noinput",
            action="store_true",
            help="Do not ask for confirmation.",
        )

    def handle(self, *args, **options):
        if not getattr(settings, "SUPABASE_STORAGE_CONFIGURED", False):
            raise CommandError(
                "Supabase Storage is not fully configured. Set all "
                "SUPABASE_STORAGE_* environment variables before syncing."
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
                self.stdout.write(f"Already in Supabase Storage: {name}")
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
