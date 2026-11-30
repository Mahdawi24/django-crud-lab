from django.urls import path
from . import views


urlpatterns = [
    path('', views.homepage),
    path('students/', views.all_students),
    path('students/create/', views.create_student),
    path('students/<int:id>/', views.student_details),
    path('students/<int:id>/edit/', views.update_student),
    path('students/<int:id>/delete/', views.delete_student),
]
