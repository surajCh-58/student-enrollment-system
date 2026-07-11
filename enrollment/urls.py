from django.urls import path
from .views import EnrollCourseView


app_name = "enroll"


urlpatterns = [

    path(
        "course/<slug:slug>/enroll/",
        EnrollCourseView,
        name="enrollcourse"
    ),

]