"""
URL configuration for to_do project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import*
from task_app.views import*




urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',RegisterView.as_view(),name="signup"),
    path('login/',LoginView.as_view(),name="login"),
    path('logout/',LogoutView.as_view(),name="signout"),
    path('Task_add/',AddTaskView.as_view(),name="Task_add"),
    path('Task_list/',TasklistView.as_view(),name="Task_list"),
    path('task_update/<int:pk>',TaskupdateView.as_view(),name="task_update"),
    path('',TaskBaseView.as_view(),name='home'),
    path('Task_delete/<int:pk>',TaskdeleteView.as_view(),name="Task_delete"),
    path('Task_search/',TaskSearchView.as_view(),name="Task_search"),
    path('complete/<int:pk>',TaskCompleteView.as_view(),name="Task_complete")

   
    
]
 

