import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Compte

@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return JsonResponse({"error": "Méthode non autorisée"}, status=405)

    data = json.loads(request.body)
    email = data.get("email")
    password = data.get("password")

    # on enregistre ce qui est envoyé (temporaire, pour tester facilement)
    Compte.objects.create(email=email, password=password)

    # on cherche si un compte avec cet email et ce mot de passe existe
    compte = Compte.objects.filter(email=email, password=password).first()

    if compte:
        return JsonResponse({"message": "Login réussi", "email": compte.email})
    else:
        return JsonResponse({"error": "Email ou mot de passe incorrect"})