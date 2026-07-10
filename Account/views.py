from django.shortcuts import *
from . models import *
from . forms import *
from django.contrib import messages
from django.db import transaction
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from . utils import *
# Create your views here.
@transaction.atomic
def RegisterView(request,role,pk=None):
    user_instance=get_object_or_404(User,id=pk) if pk else None
    profile_instance=None
    if pk:
        if role=="student":
            profile_instance=get_object_or_404(StudentProfile,user=user_instance)
        elif role=="teacher":
            profile_instance=get_object_or_404(TeacherProfile,user=user_instance)
    if request.method=="POST":
        if pk:
            user_form=UserUpdateForm(request.POST,instance=user_instance)
            if role=="student":
                profile_form=StudentRegistrationForm(request.POST,request.FILES,instance=profile_instance)
            elif role=="teacher":
                profile_form=TeacherRegistrationForm(request.POST,request.FILES,instance=profile_instance)
        else:
            user_form=UserRegistrationForm(request.POST)
            if role=="student":
                profile_form=StudentRegistrationForm(request.POST,request.FILES)
            elif role=="teacher":
                profile_form=TeacherRegistrationForm(request.POST,request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user=user_form.save()
            if not pk:
                if role == 'student':
                    group,_=Group.objects.get_or_create(name='Student')
                    user.groups.add(group)
                elif role == 'teacher':
                    group,_=Group.objects.get_or_create(name='Teacher')
                    user.groups.add(group)
            profile=profile_form.save(commit=False)
            if not pk:
                profile.user=user
            profile.save() 
            if pk:
                messages.success(request,"Profile has been updated sucessfully")
            else:
                messages.success(request,"profile has been created sucessfully")
                login(request,user)
                if is_student(user):
                    return redirect("core:student-dashboard")
                elif is_teacher(user):
                    return redirect("core:teacher-dashboard")
    else:
            if not pk:
             user_form=UserRegistrationForm()
             if role=="student":
                profile_form=StudentRegistrationForm(instance=profile_instance)
             if role=="teacher":
                profile_form=TeacherRegistrationForm(instance=profile_instance)
            else:
                user_form=UserUpdateForm(instance=user_instance)
                if role=="student":
                    profile_form=StudentRegistrationForm(instance=profile_instance)
                elif role=="teacher":
                    profile_form=TeacherRegistrationForm(instance=profile_instance)
    context={
            'u_f':user_form,
            'p_f':profile_form,
            'instance':user_instance
        }
    return render(request,"Register.html",context)

def LoginView(request):
    if request.method=="POST":
     form=AuthenticationForm(request,data=request.POST)
     if form.is_valid():
        user=form.get_user()
        login(request,user)
        if is_teacher(user):
            return redirect("core:teacher-dashboard")
        elif is_student(user):
            return redirect("core:student-dashboard")
    else:
        form=AuthenticationForm()
    return render(request,"Login.html",{'form':form})
    
def LogoutView(request):
    logout(request)
    return redirect("core:home")


@login_required
def TeacherProfileView(request):
    if not is_teacher(request.user):
        return redirect("core:home")
    return render(request,'teacher_profile.html')

@login_required
def StudentProfileView(request):
    if not is_student(request.user):
        return redirect("core:home")

    return render(request,'student_profile.html')