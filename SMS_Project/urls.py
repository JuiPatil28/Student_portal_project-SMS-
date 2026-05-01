from django.contrib import admin
from django.urls import path,include
from stud_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.home_view, name='home'),
    path('display-students/', views.get_all_Student, name='display_student'),
    path('insert-one/', views.insert_Student, name='add-students'),
    path('update-one/<int:roll>/', views.update_view, name='update-student'),
   
]