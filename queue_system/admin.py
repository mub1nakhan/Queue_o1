from django.contrib import admin
from .models import Branch, Service, QueueTicket, Notification


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "address", "owner"]
    list_display_links = ["name"]
    
    
    
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "duration", "branch", "created_at", "updated_at"]
    list_display_links = ["name"]
    search_fields = ["name"]
    
    
@admin.register(QueueTicket)
class AdminQueueTicket(admin.ModelAdmin):
    list_display = ["id", "user", "service", "number", "status", "created_at"]
    list_display_links = ["number"]
    search_fields = ["service"]
    
    

@admin.register(Notification)
class AdminNotification(admin.ModelAdmin):
    list_display = ["id", "user", "message","created_at"]
    list_display_links = ["user"]
    search_fields = ["created_at"]
    
    
  
    
