from django.urls import path,include
from.import views

urlpatterns = [
    path('',views.home,name='home'),
    path('user_register/',views.user_register,name='register'),
    path('login/',views.login_page,name='login'),
    path('logout/',views.LogOut,name='logout'),
    ]