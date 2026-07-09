from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import *
class UserRegistrationForm(UserCreationForm):
    email=forms.EmailField()
    class Meta:
        model=User
        fields=['username','first_name','last_name','email','password1','password2']
    def clean_email(self):
        email=self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already registered")
        return email
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():
            field.help_text=None

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']

    def clean_username(self):
        username = self.cleaned_data.get('username')

        qs = User.objects.filter(username=username)

        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise forms.ValidationError(
                "Username already taken"
            )

        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')

        qs = User.objects.filter(email=email)

        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise forms.ValidationError(
                "Email already registered"
            )

        return email
class StudentRegistrationForm(forms.ModelForm):
    class Meta:
        model=StudentProfile
        fields=['phone','image']

        labels={
            'phone':'Enter Phone',
            'image':'Enter Image'
        }
        widgets={
            'phone':forms.TextInput(attrs={'placeholder':'9654321800'}),
            'image':forms.FileInput()
        }

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():
            field.help_text=None
class TeacherRegistrationForm(forms.ModelForm):
    class Meta:
        model=TeacherProfile
        fields=['phone','image','qualification']

        labels={
            'phone':'Enter Phone',
            'image':'Enter Image',
            'qualification':'Enter Qualification'
        }
        widgets={
            'phone':forms.TextInput(attrs={'placeholder':'9654321800'}),
            'image':forms.FileInput(),
            'qualification':forms.TextInput(attrs={'placeholder':'Bachelor,Master..'})
        }

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():
            field.help_text=None