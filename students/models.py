from django.db import models
from django.contrib.auth.models import User
from course.models import Course

# Create your models here.

class Batch(models.Model):
    name = models.CharField(max_length=100, unique=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='batches')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Batch'
        verbose_name_plural = 'Batches'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} - {self.course.Course_Name}"


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student')
    student_id = models.CharField(max_length=20, unique=True, blank=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    address = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    date_of_admission = models.DateField(null=True, blank=True)
    graduation_date = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    zip_code = models.CharField(max_length=20, blank=True)
    nationality = models.CharField(max_length=100, blank=True)
    reference = models.CharField(max_length=200, blank=True)
    reference_number = models.CharField(max_length=50, blank=True)
    employment_status = models.CharField(max_length=100, blank=True)
    profile_image = models.ImageField(upload_to='photo/students', null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    verification_token = models.CharField(max_length=100, blank=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    date_modified = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Students'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):
        # Generate student ID if not provided
        if not self.student_id:
            # Get the current year
            from datetime import datetime
            year = datetime.now().year
            # Get the last student ID for this year
            last_student = Student.objects.filter(student_id__startswith=str(year)).order_by('student_id').last()
            if last_student:
                last_number = int(last_student.student_id.split('-')[-1])
                new_number = last_number + 1
            else:
                new_number = 1
            # Format as YYYY-XXXX
            self.student_id = f"{year}-{new_number:04d}"
        super().save(*args, **kwargs)


class Test(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='tests')
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Target Batch', help_text='Leave empty to send to all batches in the course')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    test_file = models.FileField(upload_to='tests/')
    max_score = models.FloatField(default=100)
    due_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Test'
        verbose_name_plural = 'Tests'

    def __str__(self):
        return self.title


class StudentTest(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='student_tests')
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name='student_tests')
    submitted_file = models.FileField(upload_to='submitted_tests/', null=True, blank=True)
    score = models.FloatField(null=True, blank=True)
    feedback = models.TextField(blank=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    graded_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=50, choices=[
        ('pending', 'Pending'),
        ('submitted', 'Submitted'),
        ('graded', 'Graded')
    ], default='pending')

    class Meta:
        verbose_name = 'Student Test'
        verbose_name_plural = 'Student Tests'
        unique_together = ('student', 'test')

    def __str__(self):
        return f"{self.student} - {self.test}"


class ProgressTracking(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='progress')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='progress')
    topic = models.CharField(max_length=200)
    completion_percentage = models.FloatField(default=0)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Progress Tracking'
        verbose_name_plural = 'Progress Tracking'

    def __str__(self):
        return f"{self.student} - {self.topic}"
