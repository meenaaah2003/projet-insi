import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Compte

@csrf_exempt
def login_view(request):
    data = json.loads(request.body)
    email = data.get("email")
    password = data.get("password")

    # ÉTAPE 1 : on enregistre ce qui est envoyé (temporaire, juste pour comprendre)
    Compte.objects.create(email=email, password=password)

    # ÉTAPE 2 : on cherche si un compte avec cet email existe dans la base
    compte = Compte.objects.filter(email=email, password=password).first()

    if compte:
        return JsonResponse({"message": "Login réussi", "email": compte.email})
    else:
        return JsonResponse({"error": "Email ou mot de passe incorrect"})