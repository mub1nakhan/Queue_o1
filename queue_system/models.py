from django.db import models
from django.contrib.auth.models import AbstractUser
 
class User(AbstractUser):
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.username
    
    
# Bizneslar uchun
class Branch(models.Model):
    branch_id = models.CharField(max_length=222, unique=True)
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="branches")
    
    def __str__(self):
        return self.name
    
    def get_services_count(self):
        return self.services.count()
    
    
    @staticmethod
    def generate_branch_id():
        last_branch_id = Branch.objects.all().order_by("branch_id").last()
        if not last_branch_id:
            return 1
        return int(last_branch_id.branch_id) + 1
    
    def save(self):
        if not self.branch_id:
            branch_id = self.generate_branch_id()
            self.branch_id = branch_id
            self.save()
        return super().save()
    

class Service(models.Model):
    name = models.CharField(max_length=222)
    duration = models.PositiveIntegerField(default=0)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="services")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    @property
    def fduration(self):
        hour = self.duration // 3600
        minute = (self.duration - hour * 3600) // 60
        second = self.duration % 60
        return f"{str(hour).zfill(2)}:{str(minute).zfill(2)}:{str(second).zfill(2)}" 
        # 00:05:00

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
    