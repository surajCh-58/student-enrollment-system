from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def HomeView(request):
    user_type = None

    if request.user.is_authenticated:
        if hasattr(request.user, 'studentprofile'):
            user_type = 'student'
        elif hasattr(request.user, 'teacherprofile'):
            user_type = 'teacher'

    return render(
        request,
        'home.html',
        {
            'user_type': user_type
        }
    )