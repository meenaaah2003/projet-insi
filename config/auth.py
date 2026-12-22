from ninja.security import HttpBearer
from rest_framework_simplejwt.tokens import AccessToken
from core.models import Compte

class JWTAuth(HttpBearer):
    def authenticate(self, request, token):
        try:
            validated = AccessToken(token)
            compte = Compte.objects.get(id=validated["user_id"])
            return compte
        except Exception:
            return None