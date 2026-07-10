from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from course.models import Course
from .models import Enrollment


@login_required
def EnrollCourseView(request, pk):

    if not hasattr(request.user, "studentprofile"):
        messages.error(
            request,
            "Only students can enroll."
        )
        return redirect("course:courselist")


    student = request.user.studentprofile

    course = get_object_or_404(
        Course,
        id=pk
    )


    enrollment, created = Enrollment.objects.get_or_create(
        student=student,
        course=course
    )


    if created:
        messages.success(
            request,
            "Successfully enrolled in this course."
        )
    else:
        messages.info(
            request,
            "You are already enrolled."
        )


    return redirect("course:courselist")