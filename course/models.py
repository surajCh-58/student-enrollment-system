from django.db import models
from Account.models import *
from autoslug import AutoSlugField
# Create your models here.
class Course(models.Model):
    teacher=models.ForeignKey(TeacherProfile,on_delete=models.CASCADE,related_name="courses")
    title=models.CharField(max_length=200)
    slug=AutoSlugField(populate_from="title",unique=True,null=True,default=None)
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title