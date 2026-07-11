from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Course
from .forms import CourseForm
from Account.models import TeacherProfile
from enrollment.models import Enrollment


@login_required
def AddCourseView(request, pk=None):
    course_instance = get_object_or_404(
        Course,
        id=pk,
        teacher=request.user.teacherprofile
    ) if pk else None

    if request.method == "POST":
        form = CourseForm(
            request.POST,
            instance=course_instance
        )

        if form.is_valid():

            course = form.save(commit=False)

            # Assign teacher only when creating
            if not course_instance:
                course.teacher = request.user.teacherprofile

            course.save()

            messages.success(
                request,
                "Course saved successfully."
            )

            return redirect("core:teacher-dashboard")

    else:
        form = CourseForm(instance=course_instance)

    context = {
        'form': form,
        'instance': course_instance
    }

    return render(
        request,
        "addcourse.html",
        context
    )


@login_required
def DeleteCourseView(request, pk):

    if not hasattr(request.user, 'teacherprofile'):
        return HttpResponse("Only teachers can delete courses.")

    course = get_object_or_404(
        Course,
        id=pk,
        teacher=request.user.teacherprofile
    )

    if request.method == "POST":
        course.delete()

        messages.success(
            request,
            "Course deleted successfully."
        )

    return redirect("course:teachercourses")


def CourseListView(request):
    courses = Course.objects.select_related(
        'teacher',
        'teacher__user'
    )

    return render(
        request,
        "all_courses.html",
        {
            'courses': courses
        }
    )


def CourseDetailView(request, slug):

    course = get_object_or_404(
        Course.objects.select_related(
            'teacher',
            'teacher__user'
        ),
        slug=slug
    )
    is_enroll=False
    if request.user.is_authenticated and hasattr(request.user,'studentprofile'):
        is_enroll=Enrollment.objects.filter(student=request.user.studentprofile,course=course).exists()
        
    return render(
        request,
        "coursedetail.html",
        {
            'course': course,
            'is_enrolled':is_enroll
        }
    )


@login_required
def TeacherCourseListView(request):

    if not hasattr(request.user, 'teacherprofile'):
        return HttpResponse("Only teachers can access this page.")

    teacher = request.user.teacherprofile

    courses = Course.objects.filter(
        teacher=teacher
    )

    return render(
        request,
        "teacher_courses.html",
        {
            'courses': courses
        }
    )


@login_required
def CourseStudentView(request, pk):

    if not hasattr(request.user, 'teacherprofile'):
        return HttpResponse("Only teachers can access this page.")

    teacher = request.user.teacherprofile

    course = get_object_or_404(
        Course,
        pk=pk,
        teacher=teacher
    )

    enrollments = Enrollment.objects.filter(
        course=course
    ).select_related(
        'student',
        'student__user'
    )

    return render(
        request,
        "course-students.html",
        {
            'course': course,
            'enrollments': enrollments
        }
    )