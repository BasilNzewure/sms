from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from django.conf import settings
from django.utils import timezone
from .models import Student, Test, StudentTest, ProgressTracking, Batch
from .forms import StudentRegistrationForm, StudentProfileForm, TestSubmissionForm
from course.models import Course
import random
import string


def generate_verification_token():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=30))


def student_registration(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Get the batch object
            batch = form.cleaned_data.get('batch')
            
            # Create student profile
            student = Student.objects.create(
                user=user,
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                email=form.cleaned_data['email'],
                course=form.cleaned_data['course'],
                batch=batch,
                address=form.cleaned_data['address'],
                phone=form.cleaned_data['phone'],
                city=form.cleaned_data['city'],
                state=form.cleaned_data['state'],
                zip_code=form.cleaned_data['zip_code'],
                nationality=form.cleaned_data['nationality'],
                reference=form.cleaned_data['reference'],
                reference_number=form.cleaned_data['reference_number'],
                employment_status=form.cleaned_data['employment_status'],
                verification_token=generate_verification_token(),
                is_verified=True  # Auto-verify for offline testing
            )
            
            messages.success(request, 'Registration successful! You can now login.')
            return redirect('students:student_login')
    else:
        form = StudentRegistrationForm()
    
    courses = Course.objects.all()
    return render(request, 'students/registration.html', {'form': form, 'courses': courses})


def activate_account(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    
    if user is not None and default_token_generator.check_token(user, token):
        # Activate student account
        student = Student.objects.get(user=user)
        student.is_verified = True
        student.verification_token = ''
        student.save()
        
        messages.success(request, 'Your account has been activated! You can now login.')
        return redirect('students:student_login')
    else:
        messages.error(request, 'Activation link is invalid or has expired.')
        return redirect('students:student_registration')


def student_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                # Check if user has a student profile and is verified
                if hasattr(user, 'student') and user.student.is_verified:
                    login(request, user)
                    messages.success(request, 'Login successful!')
                    return redirect('students:student_dashboard')
                else:
                    messages.error(request, 'Your account is not verified yet. Please check your email.')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'students/login.html', {'form': form})


def student_logout(request):
    logout(request)
    messages.success(request, 'Logout successful!')
    return redirect('home')


@login_required
def student_dashboard(request):
    if not hasattr(request.user, 'student'):
        messages.error(request, 'You are not registered as a student.')
        return redirect('home')
    
    student = request.user.student
    tests = Test.objects.filter(course=student.course)
    student_tests = StudentTest.objects.filter(student=student)
    progress = ProgressTracking.objects.filter(student=student)
    
    # Create a dictionary mapping test IDs to student tests
    test_status_map = {st.test.id: st for st in student_tests}
    
    context = {
        'student': student,
        'tests': tests,
        'student_tests': student_tests,
        'test_status_map': test_status_map,
        'progress': progress
    }
    return render(request, 'students/dashboard.html', context)


@login_required
def student_profile(request):
    if not hasattr(request.user, 'student'):
        messages.error(request, 'You are not registered as a student.')
        return redirect('home')
    
    student = request.user.student
    
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('students:student_profile')
    else:
        form = StudentProfileForm(instance=student)
    
    context = {
        'student': student,
        'form': form
    }
    return render(request, 'students/profile.html', context)


@login_required
def download_test(request, test_id):
    if not hasattr(request.user, 'student'):
        messages.error(request, 'You are not registered as a student.')
        return redirect('home')
    
    test = get_object_or_404(Test, id=test_id)
    
    # Check if test is for student's course
    if test.course != request.user.student.course:
        messages.error(request, 'You are not authorized to download this test.')
        return redirect('students:student_dashboard')
    
    # Create or get student test record
    student_test, created = StudentTest.objects.get_or_create(
        student=request.user.student,
        test=test
    )
    
    # Download test file
    from django.http import FileResponse
    response = FileResponse(open(test.test_file.path, 'rb'))
    response['Content-Disposition'] = f'attachment; filename="{test.title}.pdf"'
    return response


@login_required
def submit_test(request, test_id):
    if not hasattr(request.user, 'student'):
        messages.error(request, 'You are not registered as a student.')
        return redirect('home')
    
    test = get_object_or_404(Test, id=test_id)
    
    # Check if test is for student's course
    if test.course != request.user.student.course:
        messages.error(request, 'You are not authorized to submit this test.')
        return redirect('students:student_dashboard')
    
    student_test, created = StudentTest.objects.get_or_create(
        student=request.user.student,
        test=test
    )
    
    if request.method == 'POST':
        form = TestSubmissionForm(request.POST, request.FILES, instance=student_test)
        if form.is_valid():
            student_test = form.save(commit=False)
            student_test.status = 'submitted'
            student_test.submitted_at = timezone.now()
            student_test.save()
            messages.success(request, 'Test submitted successfully!')
            return redirect('students:student_dashboard')
    else:
        form = TestSubmissionForm(instance=student_test)
    
    context = {
        'test': test,
        'form': form
    }
    return render(request, 'students/submit_test.html', context)


@login_required
def view_results(request):
    if not hasattr(request.user, 'student'):
        messages.error(request, 'You are not registered as a student.')
        return redirect('home')
    
    student_tests = StudentTest.objects.filter(
        student=request.user.student,
        status='graded'
    ).order_by('-submitted_at')
    
    context = {
        'student_tests': student_tests
    }
    return render(request, 'students/results.html', context)


def get_batches_by_course(request):
    """AJAX view to get batches for a specific course"""
    from django.http import JsonResponse
    course_id = request.GET.get('course_id')
    if course_id:
        batches = Batch.objects.filter(course_id=course_id).values('id', 'name')
        return JsonResponse(list(batches), safe=False)
    return JsonResponse([], safe=False)
