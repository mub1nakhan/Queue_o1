from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse, HttpRequest
from django.views.decorators.csrf import csrf_exempt
from queue_system.models import Branch, Service, Notification, QueueTicket
# from django.contrib.auth.models import User
from queue_system.models import User
from django.contrib import messages
from django.contrib.auth import logout, login, authenticate
from django.utils import timezone


def index(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return render(request, 'index.html')


def dashboard(request: HttpRequest):
    if not request.user.is_authenticated:
        messages.warning(request, "Dashboard faqatgina tizimga kirganlar uchun mavjud! Iltimos tizimga kiring.")
        return redirect("login")
    
    branches = request.user.branches.count()

    services = Service.objects.filter(
        branch__owner=request.user
    ).count()

    today_tickets = QueueTicket.objects.filter(
        service__branch__owner=request.user,
        created_at__date=timezone.now().date()
    ).count()

    waiting = QueueTicket.objects.filter(
        service__branch__owner=request.user,
        status="waiting"
    ).count()
    
    tickets = QueueTicket.objects.filter(
    service__branch__owner=request.user
    ).order_by("-created_at")[:10]

    notifications = request.user.notifications.all()[:5]

    context = {
        "branches": branches,
        "services": services,
        "today_tickets": today_tickets,
        "waiting": waiting,
        "tickets": tickets,
        "notifications": notifications
    }

    return render(request, "dashboard.html", context)


def branches_list(request: HttpResponse):
    branches = Branch.objects.all().exclude(owner=request.user)
    services = Service.objects.all().exclude(branch__owner=request.user)
    context = {
        "branches": branches,
        "services": services,
    }
    return render(request, "branches_list.html", context)

def branch_detail(request, pk):
    branch = get_object_or_404(Branch, id=pk)
    services = branch.services.all()

    return render(request, "branch_detail.html", {
        "branch": branch,
        "services": services
    })
    

def join_queue(request, service_id):

    if not request.user.is_authenticated:
        messages.error(request, "Login required")
        return redirect("login")

    service = get_object_or_404(Service, id=service_id)

    number = QueueTicket.objects.filter(
        service=service
    ).count() + 1

    QueueTicket.objects.create(
        user=request.user,
        service=service,
        number=f"A{number:03}"
    )

    messages.success(request, "You joined the queue!")

    return redirect("branch_detail", pk=service.branch.id)
    

def login_view(request: HttpRequest):
    if request.user.is_authenticated:
        messages.info(request, "Siz tizimga allaqachon kirgansiz!")
        return redirect("dashboard")
    
    if request.method == "POST":
        phone_number = request.POST.get("phone_number", None)
        password = request.POST.get("password", None)
        
        if not phone_number:
            messages.error(request, "Telefon raqam kiriting!")
            return redirect("login")
        
        user = authenticate(username=phone_number, password=password)
        
        if not user:
            messages.error(request, "Telefon raqam yoki parol xato!")
            return redirect("login")
        
        login(request, user)
        return redirect("dashboard")
        
    
    return render(request, "login.html")

def logout_view(request: HttpRequest):
    logout(request)
    messages.info(request, "Tizimdan chiqildi!")
    return redirect("index")


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        phone_number = request.POST.get("phone_number")

        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Bunday username allaqachon mavjud...')
            return redirect('register')
        
        if password1 != password2:
            messages.error(request,'Parollar bir biriga mos emas🥲')
            return redirect('register')
        
        
        user = User.objects.create_user(
            username=username,
            password=password1,   
        )
        
        login(request, user)
        return redirect('dashboard')
    return render(request, 'register.html')


def services_list(request):
    services = Service.objects.all()
    context = {
        "services": services
    }

    return render(request, "services.html", context)


def service_detail(request, id):
    service = get_object_or_404(Service, id=id)
    context = {"service": service}
    return render(request, "service_detail.html", context)

        
        







# def test_api(request):
#     return JsonResponse(
        
#         {
#             "success": True,
#             "messages": "queue tizim uchun api ishga tushdi"
            
                
#         }
#     )
    
# @csrf_exempt
# def servic_comforts_api(request):
#     name = User.objects.get(id = 1)
#     duration = request.POST.get("duration", None)
#     branch = Branch.objects.all()
    
    
    
#     if not name:
#         return JsonResponse({
            
#             "success": True,
#             "messages": "servislarni tanlang"
            
#             })
        
#     Service.objects.create(
#         name=name,
#         duration= duration,
#         branch=branch
        
#     )
    
#     return JsonResponse({
        
#         "success": True,
#         "message": "yaratildi"
        
        
#     })   