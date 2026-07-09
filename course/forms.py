from django import forms
from . models import *
class CourseForm(forms.ModelForm):
    class Meta:
        model=Course
        fields=['title','description']

        labels={
            'title':'Title',
            'description':'Description'
        }
        widgets={
            'title':forms.TextInput(attrs={'placeholder':'Django REST Framework'}),
            'description':forms.Textarea()
        }