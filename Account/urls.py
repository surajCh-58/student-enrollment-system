from django.urls import path
from . import views
app_name = 'Profile'

urlpatterns = [
    path('register/<str:role>/', views.RegisterView, name='register'),
    path('update/<str:role>/<int:pk>/', views.RegisterView, name='update'),
    path('login/', views.LoginView, name='login'),
    path('logout/',views.LogoutView,name="logout"),
    path('teacher_profile',views.TeacherProfileView,name="teacher_profile"),
    path('student_profile',views.StudentProfileView,name="student_profile")
]