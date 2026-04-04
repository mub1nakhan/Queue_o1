
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("branches/", views.branches_list, name="branches"),
    path("branch/<int:pk>/", views.branch_detail, name="branch_detail"),
    path("join/<int:service_id>/", views.join_queue, name="join_queue"),
    path("register/", views.register_view, name="register"),
    path("services/", views.services_list, name="services"),
    path("services/<int:id>/", views.service_detail, name="service_detail"),
]