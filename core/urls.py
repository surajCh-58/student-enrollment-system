from django.urls import path
from . import views
app_name="core"
urlpatterns = [
      path('',views.HomeView,name="home"),
      path('teacher/dashboard',views.TeacherDashboardView,name="teacher-dashboard"),
      path('student/dashboard',views.StudentDashboardView,name="student-dashboard")
]
