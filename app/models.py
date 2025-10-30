from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    email =models.EmailField()
    age =models.IntegerField()
    contact =models.IntegerField()
    course =models.CharField(max_length=50)

    class Meta:
        db_table = "Student"

    def __str__(sefl):
        return sefl.name