from functools import wraps
from django.http import Http404
from django.shortcuts import redirect


def permission_required_or_404(perm):
    """
    Decorator that redirects to the 404 page if the user is not authenticated
    or does not have the given permission. Superusers pass automatically.

    Usage:
        @permission_required_or_404('app.change_model')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            user = request.user

            # Not logged in → redirect to login
            if not user.is_authenticated:
                return redirect('login')  # adjust to your login URL name

            # Logged in but no permission (superuser bypasses this)
            if not user.has_perm(perm):
                return redirect('gage_404')

            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


def allowed_groups_or_404(allowed_groups=[]):
    """Verifika se user ne'e tama iha grupu ruma ne'ebé ita definisii."""
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            user = request.user
            
            # AnonymousUser la bele asesu
            if not user.is_authenticated:
                return redirect('gage_404')
            
            # Superuser kualifika beibeik (optional)
            if user.is_superuser:
                return view_func(request, *args, **kwargs)
                
            # Cek se user halo parte husi grupu sira iha lista
            if user.groups.filter(name__in=allowed_groups).exists():
                return view_func(request, *args, **kwargs)
                
            return redirect('gage_404')
        return _wrapped_view
    return decorator


def user_level_or_404(is_staff_only=False, is_superuser_only=False):
    """Verifika level user (is_staff ka is_superuser)."""
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            user = request.user
            
            if not user.is_authenticated:
                return redirect('gage_404')
            
            if is_superuser_only and not user.is_superuser:
                return redirect('gage_404')
                
            if is_staff_only and not user.is_staff:
                return redirect('gage_404')
                
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


