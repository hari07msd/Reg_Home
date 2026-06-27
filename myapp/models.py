from django.db import models

class Student(models.Model):
    username = models.CharField(max_length=30)
    name = models.CharField(max_length=30)
    email = models.EmailField()
    mobile = models.CharField(max_length=10)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username