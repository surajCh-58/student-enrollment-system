from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from course.models import Course
from .models import Enrollment


@login_required
def EnrollCourseView(request, slug):

    if not hasattr(request.user, "studentprofile"):
        messages.error(
            request,
            "Only students can enroll."
        )
        return redirect("course:courselist")


    student = request.user.studentprofile

    course = get_object_or_404(
        Course,
        slug=slug
    )

    enrollment=Enrollment.objects.filter(course=course,student=student)
    if enrollment.exists():
        enrollment.delete()
        messages.success(request,"Unenrolled sucessfully")

    else:
        Enrollment.objects.create(
        student=student,
        course=course
    )
        messages.success(
            request,
            "Successfully enrolled in this course."
        )

  
    return redirect("course:courselist")