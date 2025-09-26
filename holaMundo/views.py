from django.http import HttpResponse

def inicio(request):
    return HttpResponse("endpoint: /api/hola")

def hola_mundo(request):
    return HttpResponse("hola mundo!")

