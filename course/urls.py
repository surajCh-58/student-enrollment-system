from django.urls import path
from . import views
app_name='Course'

urlpatterns = [
    path('add-course',views.AddCourseView,name="addcourse"),
    path('edit-course',views.AddCourseView,name="editcourse"),
    path('delete-course',views.DeleteCourseView,name="deletecourse"),
    path('course-list',views.CourseListView,name="courselist"),
    path('<slug:slug>/',views.CourseDetailView,name="coursedetail"),
    path('my-courses',views.TeacherCourseListView,name="teachercourses"),
    path('all-students',views.CourseStudentView,name="allstudents")
]
