from ninja import NinjaAPI
from .schemas import LoginSchema
from .services import login_user

api = NinjaAPI()

@api.post("/login")
def login(request, data: LoginSchema):
    try:
        result = login_user(data)
        return {"message": "Login réussi", "data": result}
    except Exception as e:
        return {"error": str(e)}