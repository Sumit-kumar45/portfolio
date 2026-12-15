from urllib.parse import quote

from django.conf import settings
from storages.backends.s3 import S3Storage


class SupabaseMediaStorage(S3Storage):
    """Store project media in a public Supabase Storage bucket via its S3 API."""

    def url(self, name, parameters=None, expire=None, http_method=None):
        base = settings.SUPABASE_STORAGE_PUBLIC_URL_BASE.rstrip("/")
        encoded_name = quote(name.lstrip("/"), safe="/")
        return f"{base}/{encoded_name}"
