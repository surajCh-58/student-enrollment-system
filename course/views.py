from django.shortcuts import *
from . forms import *
from . models import *
from django.contrib import messages
from Account.models import *
from enrollment.models import *
from django.contrib.auth.decorators import login_required
from enrollment.models import *
# Create your views here.
@login_required
def AddCourseView(request,pk=None):
    course_instance=get_object_or_404(Course,id=pk) if pk else None
    if request.method=="POST":
        form=CourseForm(request.POST,instance=course_instance)
        if form.is_valid():
            form.save()
            return redirect("course:teachercourses")
    else:
        form=CourseForm(request.POST)
    context={
        'form':form,
        'instance':course_instance
    }
    return render(request,"addcourse.html",context)

def DeleteCourseView(request,pk):
    course=get_object_or_404(Course,id=pk)
    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted successfully.")
        return redirect('course:teacher_dashboard')
    
    return redirect('course:teacher_dashboard')


def CourseListView(request):
    course=Course.objects.all()
    return render(request,"allcourse.html",{'courses':course})

def CourseDetailView(request,slug):
    course=get_object_or_404(Course,slug=slug)
    context={
        'course':course
    }
    return render(request,"coursedetail.html",context)

@login_required
def TeacherCourseListView(request):
    teacher=request.user.teacherprofile

    courses=Course.objects.filter(teacher=teacher)

    context={
        'courses':courses
    }
    return render(request,"teacher_courses.html",context)

@login_required
def CourseStudentView(request,pk):
    teacher=request.user.teacherprofile
    course=get_object_or_404(Course,pk=pk,teacher=teacher)
    enrollments=Enrollment.objects.filter(course=course).select_related('student','student__user')

    return render(request,"course-students.html",{'course':course,'enrollments':enrollments})