from django.contrib import admin
from .models import Branch, Service, QueueTicket, Notification



class ServiceInlineAdmin(admin.TabularInline):
    model = Service
    extra = 1


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "services_count", "address", "owner"]
    readonly_fields = ["branch_id"]
    list_display_links = ["name"]
    inlines = [ServiceInlineAdmin]
    
    
    def services_count(self, obj):
        return obj.get_services_count()

    services_count.short_description = "Servislar soni"
    
    
    
    
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "duration", "fduration", "branch", "created_at", "updated_at"]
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
    
    
  
    
