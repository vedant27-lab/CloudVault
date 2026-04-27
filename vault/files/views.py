from django.shortcuts import render, redirect
from django.http import FileResponse, JsonResponse, Http404
from django.utils import timezone
from django.db.models import Sum, Count
from datetime import timedelta
import mimetypes
import os

from .models import File


# ─── Maximum upload size (50MB) ───
MAX_UPLOAD_SIZE = 50 * 1024 * 1024

EXPIRY_CHOICES = {
    '1': 1,
    '6': 6,
    '12': 12,
    '24': 24,
    '48': 48,
    '168': 168,   # 7 days
}


def home(request):
    """Landing page with hero section."""
    # Gather some stats for the landing page
    total_files = File.objects.count()
    total_size = File.objects.aggregate(total=Sum('file_size'))['total'] or 0
    # Human-readable total size
    size_display = _human_size(total_size)
    context = {
        'total_files': total_files,
        'size_display': size_display,
    }
    return render(request, 'home.html', context)


def upload_file(request):
    """Handle file uploads with password protection & custom settings."""
    context = {}

    if request.method == 'POST' and request.FILES.get('file'):
        try:
            uploaded = request.FILES['file']

            # ── File size validation ──
            if uploaded.size > MAX_UPLOAD_SIZE:
                context['error'] = f"File too large. Maximum size is 50 MB."
                return render(request, 'upload.html', context)

            # ── Expiry time ──
            expiry_hours = EXPIRY_CHOICES.get(
                request.POST.get('expiry', '24'), 24
            )
            expiry_time = timezone.now() + timedelta(hours=expiry_hours)

            # ── Max downloads ──
            try:
                max_dl = int(request.POST.get('max_downloads', '1'))
                max_dl = min(max(max_dl, 1), 10)  # Clamp 1-10
            except (ValueError, TypeError):
                max_dl = 1

            # ── Create file record ──
            obj = File.objects.create(
                file=uploaded,
                original_name=uploaded.name,
                file_size=uploaded.size,
                content_type=uploaded.content_type or mimetypes.guess_type(uploaded.name)[0] or 'application/octet-stream',
                expiry_time=expiry_time,
                max_downloads=max_dl,
            )

            # ── Password protection (optional) ──
            password = request.POST.get('password', '').strip()
            if password:
                obj.set_password(password)
                obj.save()

            # ── Context for success template ──
            context['file_uuid'] = str(obj.uuid)
            context['original_name'] = obj.original_name
            context['file_size_display'] = obj.human_file_size
            context['expiry_time'] = expiry_time.strftime("%Y-%m-%d %H:%M:%S")
            context['expiry_hours'] = expiry_hours
            context['max_downloads'] = max_dl
            context['is_protected'] = obj.is_password_protected
            context['success'] = True

        except Exception as e:
            context['error'] = f"Upload failed: {str(e)}"

    return render(request, 'upload.html', context)


def download_file(request):
    """Handle file access, password verification, and serving."""
    context = {}

    if request.method == 'POST':
        uuid_str = request.POST.get('uuid', '').strip()

        if not uuid_str:
            context['error'] = 'invalid'
            return render(request, 'download.html', context)

        try:
            obj = File.objects.get(uuid=uuid_str)

            # ── Expired? ──
            if obj.is_expired:
                _safe_delete(obj)
                context['error'] = 'expired'
                return render(request, 'download.html', context)

            # ── Intrusion detection ──
            if obj.is_intrusion_detected:
                _safe_delete(obj)
                context['error'] = 'deleted_intrusion'
                return render(request, 'download.html', context)

            # ── Download limit reached ──
            if obj.is_download_limit_reached:
                _safe_delete(obj)
                context['error'] = 'max_downloads'
                return render(request, 'download.html', context)

            # ── Password check (if protected) ──
            if obj.is_password_protected:
                password_attempt = request.POST.get('password', '').strip()
                if not password_attempt:
                    # Show password prompt
                    context['needs_password'] = True
                    context['file_uuid'] = str(obj.uuid)
                    context['original_name'] = obj.original_name
                    context['file_size_display'] = obj.human_file_size
                    context['time_remaining'] = obj.time_remaining
                    return render(request, 'download.html', context)

                if not obj.check_password(password_attempt):
                    obj.wrong_attempts += 1
                    obj.save()
                    if obj.wrong_attempts >= 3:
                        _safe_delete(obj)
                        context['error'] = 'deleted_intrusion'
                        return render(request, 'download.html', context)
                    context['error'] = 'wrong_password'
                    context['attempts_left'] = 3 - obj.wrong_attempts
                    context['file_uuid'] = str(obj.uuid)
                    return render(request, 'download.html', context)

            # ── Valid access ──
            obj.download_count += 1
            obj.save()

            context['file_url'] = obj.file.url
            context['original_name'] = obj.original_name
            context['file_size_display'] = obj.human_file_size
            context['success'] = True

            # Auto-delete if limit reached after this download
            if obj.download_count >= obj.max_downloads:
                context['final_download'] = True

            return render(request, 'download.html', context)

        except File.DoesNotExist:
            context['error'] = 'invalid'

    return render(request, 'download.html', context)


def dashboard(request):
    """Public dashboard with vault statistics."""
    now = timezone.now()

    total_files = File.objects.count()
    active_files = File.objects.filter(expiry_time__gt=now).count()
    expired_count = File.objects.filter(expiry_time__lte=now).count()
    protected_count = File.objects.filter(is_password_protected=True).count()
    total_size = File.objects.aggregate(total=Sum('file_size'))['total'] or 0
    total_downloads = File.objects.aggregate(total=Sum('download_count'))['total'] or 0

    # Recent uploads (last 10, anonymized)
    recent = File.objects.order_by('-created_at')[:10]
    recent_files = []
    for f in recent:
        name = f.original_name
        # Mask filename for privacy: show first 3 chars + extension
        if len(name) > 6:
            ext = os.path.splitext(name)[1]
            name = name[:3] + '***' + ext
        recent_files.append({
            'name': name,
            'size': f.human_file_size,
            'time_remaining': f.time_remaining,
            'is_protected': f.is_password_protected,
            'downloads': f.download_count,
            'max_downloads': f.max_downloads,
            'created_at': f.created_at,
        })

    context = {
        'total_files': total_files,
        'active_files': active_files,
        'expired_count': expired_count,
        'protected_count': protected_count,
        'total_size': _human_size(total_size),
        'total_downloads': total_downloads,
        'recent_files': recent_files,
    }
    return render(request, 'dashboard.html', context)


def about(request):
    """About / How It Works page."""
    return render(request, 'about.html')


def api_check_uuid(request):
    """AJAX endpoint to check if a UUID exists and get file info."""
    if request.method == 'POST':
        uuid_str = request.POST.get('uuid', '').strip()
        try:
            obj = File.objects.get(uuid=uuid_str)
            if obj.is_expired or obj.is_intrusion_detected or obj.is_download_limit_reached:
                return JsonResponse({'exists': False})
            return JsonResponse({
                'exists': True,
                'name': obj.original_name,
                'size': obj.human_file_size,
                'needs_password': obj.is_password_protected,
                'time_remaining': obj.time_remaining,
                'downloads_left': obj.max_downloads - obj.download_count,
            })
        except File.DoesNotExist:
            return JsonResponse({'exists': False})
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def cleanup_expired(request):
    """Cleanup expired files — can be called via cron or management command."""
    now = timezone.now()
    expired = File.objects.filter(expiry_time__lte=now)
    count = expired.count()
    for f in expired:
        _safe_delete(f)
    return JsonResponse({'deleted': count})


# ─── Helpers ───

def _safe_delete(file_obj):
    """Delete file from storage and database."""
    try:
        if file_obj.file and os.path.isfile(file_obj.file.path):
            os.remove(file_obj.file.path)
    except Exception:
        pass
    file_obj.delete()


def _human_size(size_bytes):
    """Convert bytes to human-readable string."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"
