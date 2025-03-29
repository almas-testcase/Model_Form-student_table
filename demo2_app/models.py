from django.db import models

# Create your models here.

class Student_Table(models.Model):
    name=models.CharField(max_length=10)
    email=models.EmailField()
    id=models.IntegerField(primary_key=True)

    def __str__(self):
        return self.name