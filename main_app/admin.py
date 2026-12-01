from django.contrib import admin
from .models import Note, Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'owner', 'is_enrolled')
    list_filter = ('is_enrolled',)
    search_fields = ('first_name', 'last_name', 'email', 'owner__username')


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'created_at')
    search_fields = ('title', 'student__first_name', 'student__last_name')
