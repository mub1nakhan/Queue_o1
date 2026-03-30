from django.db import models
from django.contrib.auth.models import AbstractUser
 
class User(AbstractUser):
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.username
    
    
class Branch(models.Model):
    branch_id = models.CharField(max_length=222, unique=True)
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="branches")

class Service(models.Model):
    service_id = models.CharField(max_length=255, unique=True)
    name = models.CharField(max_length=222)
    duration = models.DateTimeField(auto_now_add=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="services")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.branch.name})"
    
class QueueTicket(models.Model):

    STATUS_CHOICES = (
        ("waiting", "Kutilyapti"),
        ("called", "Chaqirildi"),
        ("serving", "Xizmat ko‘rsatilmoqda"),
        ("done", "Tugatildi"),
        ("cancelled", "Bekor qilindi"),
    )

    ticket_id = models.CharField(max_length=144, unique=True)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tickets")

    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, related_name="tickets")

    number = models.CharField(max_length=21)
    status = models.CharField(max_length=23, choices=STATUS_CHOICES, default="waiting")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket {self.number} - {self.status}"    
    

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notifications")

    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}"
    
    
    
    