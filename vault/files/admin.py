from django.contrib import admin
from .models import File


@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = (
        'original_name', 'uuid', 'human_file_size', 'is_password_protected',
        'download_count', 'max_downloads', 'wrong_attempts',
        'time_remaining', 'created_at',
    )
    list_filter = ('is_password_protected', 'created_at')
    search_fields = ('original_name', 'uuid')
    readonly_fields = ('uuid', 'created_at', 'file_size', 'content_type')
    ordering = ('-created_at',)
