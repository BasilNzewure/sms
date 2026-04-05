from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student, StudentTest, Batch
from course.models import Course


class StudentRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    course = forms.ModelChoiceField(queryset=Course.objects.all(), required=True)
    batch = forms.ModelChoiceField(queryset=Batch.objects.none(), required=False, label='Batch')
    address = forms.CharField(widget=forms.Textarea, required=True)
    phone = forms.CharField(max_length=20, required=True)
    city = forms.CharField(max_length=100, required=True)
    state = forms.CharField(max_length=100, required=True)
    zip_code = forms.CharField(max_length=20, required=True)
    nationality = forms.CharField(max_length=100, required=True)
    reference = forms.CharField(max_length=200, required=False)
    reference_number = forms.CharField(max_length=50, required=False)
    employment_status = forms.CharField(max_length=100, required=True)

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2', 'first_name', 'last_name', 'email',
                  'course', 'batch', 'address', 'phone', 'city', 'state', 'zip_code',
                  'nationality', 'reference', 'reference_number', 'employment_status']


class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'city', 'state',
                  'zip_code', 'nationality', 'reference', 'reference_number', 'employment_status',
                  'profile_image', 'batch']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }


class TestSubmissionForm(forms.ModelForm):
    class Meta:
        model = StudentTest
        fields = ['submitted_file']
