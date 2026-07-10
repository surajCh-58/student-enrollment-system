from django.urls import path
from . import views
app_name='course'

urlpatterns = [
    path('add-course',views.AddCourseView,name="addcourse"),
    path('edit-course/<int:pk>',views.AddCourseView,name="editcourse"),
    path('delete-course/<int:pk>',views.DeleteCourseView,name="deletecourse"),
    path('course-list',views.CourseListView,name="courselist"),
    path('<slug:slug>/',views.CourseDetailView,name="coursedetail"),
    path('my-courses',views.TeacherCourseListView,name="teachercourses"),
    path('all-students/<int:pk>',views.CourseStudentView,name="allstudents")
]
