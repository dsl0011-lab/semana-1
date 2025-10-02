import json
from django.http import HttpResponse, JsonResponse
from .models import users
#desactivado por el uso de JWT
# from django.views.decorators.csrf import csrf_exempt

#semana_1
def inicio(request):
    return HttpResponse("endpoint: /api/hola")

def hola_mundo(request):
    return HttpResponse("hola mundo!")

#semana_2
#desactivado por el uso de JWT
# @csrf_exempt
def register(request):
    if(request.method == "POST"):
        try:
            #decodificacion de la informacion recibida
            body = json.loads(request.body.decode('utf-8'))      

            emailRegistered = users.objects.filter(email=body.get("email").strip()).first()
            usernameRegistered = users.objects.filter(username=body.get("username").strip()).first()

            #verificacion de datos repetidos
            if emailRegistered != None:
                return JsonResponse({"message": "Email en uso, ingresa otro"}, status=400)
            elif usernameRegistered != None:
                return JsonResponse({"message": "Username ya en uso, ingresa otro"}, status=400)
            
            #si no hay datos repetidos, se crea el usuario
            users.objects.create(
                username=body.get("username"),
                realname=body.get("realname"),
                password=body.get("password"),
                email=body.get("email"), 
                gender=body.get("gender"),
            )

        except json.JSONDecodeError:
            return JsonResponse({"error": "error en los datos recibidos"}, status=400)
        return JsonResponse({"message": "login exitoso", "usuario": body.get("username"), "genero": body.get("gender")}, status=201)
    return JsonResponse({"message": "metodo no permitido"}, status=405)


def login(request):
    if(request.method == "POST"):
        try:
            body = json.loads(request.body.decode('utf-8'))      
            email = body.get("email").strip()
            password = body.get("password").strip()

            user = users.objects.filter(email=email).first()
            if user == None:
                return JsonResponse({"error": "Usuario no encontrado"}, status=404)
            elif user.password != password:
                return JsonResponse({"error": "Contraseña invalida"}, status=401)
            else:
                return JsonResponse({"message": "login exitoso", "username": user.username, "gender": user.gender}, status=200)

        except json.JSONDecodeError:
            return JsonResponse({"error": "Ha ocurrido un problema, intentalo más tarde"}, status=400)
    else:
        return JsonResponse({"message": "metodo no permitido"}, status=405)