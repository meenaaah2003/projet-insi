from rest_framework_simplejwt.tokens import RefreshToken
from core.models import Compte

def login_user(data):
    try:
        compte = Compte.objects.get(email=data.email)
    except Compte.DoesNotExist:
        raise Exception("Email ou mot de passe incorrect")

    if not compte.check_password(data.password):
        raise Exception("Email ou mot de passe incorrect")

    refresh = RefreshToken.for_user(compte)
    return {
        "access": str(refresh.access_token),
        "refresh": str(refresh),
        "compte_id": compte.id,
        "email": compte.email,
    }