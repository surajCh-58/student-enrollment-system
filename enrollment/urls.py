from django.urls import path
from .views import EnrollCourseView


app_name = "enroll"


urlpatterns = [

    path(
        "course/<int:pk>/enroll/",
        EnrollCourseView,
        name="enrollcourse"
    ),

]