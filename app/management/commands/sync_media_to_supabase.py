from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand, CommandError
from django.core.files.storage import default_storage


class Command(BaseCommand):
    help = "Upload repository-backed public media files to Supabase Storage."

    def add_arguments(self, parser):
        parser.add_argument(
            "--noinput",
            action="store_true",
            help="Do not ask for confirmation.",
        )
        parser.add_argument(
            "--optional",
            action="store_true",
            help="Exit successfully without syncing when Supabase Storage is not configured.",
        )

    def handle(self, *args, **options):
        if not getattr(settings, "SUPABASE_STORAGE_CONFIGURED", False):
            if options["optional"]:
                self.stdout.write("Supabase Storage is not configured; skipping media sync.")
                return
            raise CommandError(
                "Supabase Storage is not fully configured. Set all "
                "SUPABASE_STORAGE_* environment variables before syncing."
            )

        media_root = Path(settings.MEDIA_ROOT)
        if not media_root.is_dir():
            raise CommandError(f"Media directory does not exist: {media_root}")

        files = sorted(path for path in media_root.rglob("*") if path.is_file())
        uploaded = 0
        already_present = 0

        for source in files:
            name = source.relative_to(media_root).as_posix()
            if default_storage.exists(name):
                already_present += 1
                self.stdout.write(f"Already in Supabase Storage: {name}")
                continue

            with source.open("rb") as source_file:
                saved_name = default_storage.save(name, File(source_file))
            uploaded += 1
            self.stdout.write(self.style.SUCCESS(f"Uploaded {name} as {saved_name}"))

        self.stdout.write(
            self.style.SUCCESS(
                f"Media sync complete: {uploaded} uploaded, "
                f"{already_present} already present, {len(files)} total files."
            )
        )
