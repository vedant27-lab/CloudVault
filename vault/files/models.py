from django.db import models
from django.utils import timezone
import uuid
import hashlib


class File(models.Model):
    """Secure file storage model with self-destruct capabilities."""
    file = models.FileField(upload_to='uploads/')
    original_name = models.CharField(max_length=500, blank=True)
    file_size = models.BigIntegerField(default=0)
    content_type = models.CharField(max_length=200, blank=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True, db_index=True)
    password_hash = models.CharField(max_length=128, blank=True, null=True)
    expiry_time = models.DateTimeField(null=True, blank=True)
    download_count = models.IntegerField(default=0)
    max_downloads = models.IntegerField(default=1)
    wrong_attempts = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    is_password_protected = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.original_name} ({self.uuid})"

    def set_password(self, raw_password):
        """Hash and store a password for this file."""
        self.password_hash = hashlib.sha256(raw_password.encode()).hexdigest()
        self.is_password_protected = True

    def check_password(self, raw_password):
        """Verify a password attempt."""
        return self.password_hash == hashlib.sha256(raw_password.encode()).hexdigest()

    @property
    def is_expired(self):
        if self.expiry_time:
            return timezone.now() > self.expiry_time
        return False

    @property
    def is_download_limit_reached(self):
        return self.download_count >= self.max_downloads

    @property
    def is_intrusion_detected(self):
        return self.wrong_attempts >= 3

    @property
    def human_file_size(self):
        """Return human-readable file size."""
        size = self.file_size
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"

    @property
    def time_remaining(self):
        """Return human-readable time remaining before expiry."""
        if not self.expiry_time:
            return "Never"
        delta = self.expiry_time - timezone.now()
        if delta.total_seconds() <= 0:
            return "Expired"
        hours, remainder = divmod(int(delta.total_seconds()), 3600)
        minutes, _ = divmod(remainder, 60)
        if hours > 24:
            days = hours // 24
            return f"{days}d {hours % 24}h"
        return f"{hours}h {minutes}m"
