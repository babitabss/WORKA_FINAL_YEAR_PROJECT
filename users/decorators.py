from functools import wraps
from django.http import JsonResponse

def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(self, request, *args, **kwargs):
            if not hasattr(request, 'user_role') or request.user_role not in allowed_roles:
                return JsonResponse({'error': 'Access denied'}, status=403)
            return view_func(self, request, *args, **kwargs)
        return _wrapped_view
    return decorator
