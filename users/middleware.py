from django.http import JsonResponse
from rest_framework_simplejwt.authentication import JWTAuthentication


class RoleBasedAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Skip public endpoints (register/login/token refresh)
        if request.path.endswith(('register/', 'login/', 'token/refresh/')):
            return self.get_response(request)

        # Default role
        request.user_role = None
        auth_header = request.headers.get('Authorization')

        # JWT validation
        if auth_header and auth_header.startswith('Bearer '):
            try:
                token = auth_header.split(' ')[1]
                validated_token = JWTAuthentication().get_validated_token(token)
                user = JWTAuthentication().get_user(validated_token)
                request.user = user
                request.user_role = user.role
                print("DEBUG: request.user_role =", request.user_role)
            except:
                return JsonResponse({'error': 'Invalid token'}, status=401)

        # Continue processing request
        response = self.get_response(request)
        return response
