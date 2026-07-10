from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from Account.utils import *

def HomeView(request):
   context={}
   if request.user.is_authenticated:
      context['is_student']=is_student(request.user)
      context['is_teacher']=is_teacher(request.user)
      if context['is_student']:
         context['profile']=request.user.studentprofile
      elif context['is_teacher']:
         context['profile']=request.user.teacherprofile
   return render(
        request,
        'home.html',context
    )

def TeacherDashboardView(request):
    return render(
        request,
        "teacherdashboard.html",
        {
            "is_teacher": is_teacher(request.user),
            "profile": request.user.teacherprofile,
        }
    )

def StudentDashboardView(request):
   return render(request,"studentdashboard.html",{
      "is_student": is_student(request.user),
      "profile": request.user.studentprofile,
   })