from django.urls import include, path
from . import views


urlpatterns = [
    path('', views.homepage, name='home'),
    path('signup/', views.signup, name='signup'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('students/', views.all_students, name='students'),
    path('students/create/', views.create_student, name='student-create'),
    path('students/<int:id>/', views.student_details, name='student-detail'),
    path('students/<int:id>/edit/', views.update_student, name='student-update'),
    path('students/<int:id>/delete/', views.delete_student, name='student-delete'),
    path('students/<int:student_id>/notes/create/', views.create_note, name='note-create'),
    path('students/<int:student_id>/notes/<int:note_id>/', views.note_details, name='note-detail'),
    path('students/<int:student_id>/notes/<int:note_id>/edit/', views.update_note, name='note-update'),
    path('students/<int:student_id>/notes/<int:note_id>/delete/', views.delete_note, name='note-delete'),
]
