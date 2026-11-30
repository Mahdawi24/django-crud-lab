from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    is_enrolled = models.BooleanField(default=False)

    class Meta:
        ordering = ['last_name', 'first_name']
        db_table = 'students'

