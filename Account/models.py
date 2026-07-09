from django.db import models
from django.contrib.auth.models import User,Group
# Create your models here.
class StudentProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    phone=models.CharField(max_length=20)
    image=models.ImageField(upload_to='avatar',null=True,blank=True)

class TeacherProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    phone=models.CharField(max_length=20)
    image=models.ImageField(upload_to='avatar',null=True,blank=True)
    qualification=models.CharField(max_length=50)