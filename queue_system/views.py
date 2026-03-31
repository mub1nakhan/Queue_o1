from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from queue_system.models import Branch, Service, Notification, QueueTicket
from django.contrib.auth.models import User


def index(request):
    return render(request, 'index.html')


def test_api(request):
    return JsonResponse(
        
        {
            "success": True,
            "messages": "queue tizim uchun api ishga tushdi"
            
                
        }
    )
    
@csrf_exempt
def servic_comforts_api(request):
    name = User.objects.get(id = 1)
    duration = request.POST.get("duration", None)
    branch = Branch.objects.all()
    
    
    
    if not name:
        return JsonResponse({
            
            "success": True,
            "messages": "servislarni tanlang"
            
            })
        
    Service.objects.create(
        name=name,
        duration= duration,
        branch=branch
    )
    
    return JsonResponse({
        
        "success": True,
        "message": "yaratildi"
        
        
    })   
    
    
    
    