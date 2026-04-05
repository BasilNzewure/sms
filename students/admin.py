from django.contrib import admin
from django.core.mail import send_mail
from django.conf import settings
from .models import Student, Test, StudentTest, ProgressTracking, Batch


@admin.register(Batch)
class BatchAdmin(admin.ModelAdmin):
    list_display = ['name', 'course', 'created_at']
    search_fields = ['name', 'course__Course_Name']
    list_filter = ['course']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'first_name', 'last_name', 'email', 'course', 'batch', 'is_verified']
    search_fields = ['first_name', 'last_name', 'email', 'student_id', 'batch']
    list_filter = ['course', 'batch', 'is_verified', 'employment_status']


@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'batch', 'max_score', 'due_date', 'created_at']
    search_fields = ['title', 'description', 'batch']
    list_filter = ['course', 'batch']
    actions = ['send_test_to_students']
    
    def send_test_to_students(self, request, queryset):
        """Send test notification to students in the course, optionally filtered by batch"""
        sent_count = 0
        for test in queryset:
            # Get students enrolled in this course, optionally filtered by batch
            if test.batch:
                students = Student.objects.filter(
                    course=test.course, 
                    batch=test.batch,
                    is_verified=True
                )
                target_info = f"course '{test.course.Course_Name}' and batch '{test.batch}'"
            else:
                students = Student.objects.filter(course=test.course, is_verified=True)
                target_info = f"course '{test.course.Course_Name}' (all batches)"
            
            if not students.exists():
                self.message_user(request, f'No students found for {target_info}', level='warning')
                continue
                
            subject = f'New Test Available: {test.title}'
            message = f'''
Dear Student,

A new test has been assigned to you.

Test Details:
- Title: {test.title}
- Course: {test.course.Course_Name}
- Batch: {test.batch if test.batch else 'All Batches'}
- Description: {test.description}
- Max Score: {test.max_score}
- Due Date: {test.due_date if test.due_date else 'No due date'}

Please log in to your student dashboard to download and complete the test.

Best regards,
Course Administration
'''
            
            # Get all email addresses
            recipient_list = [student.email for student in students if student.email]
            
            if recipient_list:
                try:
                    send_mail(
                        subject,
                        message,
                        settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@example.com',
                        recipient_list,
                        fail_silently=False,
                    )
                    sent_count += len(recipient_list)
                except Exception as e:
                    self.message_user(request, f'Error sending email: {str(e)}', level='error')
            
            # Also create StudentTest records for all students
            for student in students:
                StudentTest.objects.get_or_create(
                    student=student,
                    test=test,
                    defaults={'status': 'pending'}
                )
        
        self.message_user(request, f'Test notification sent to {sent_count} students!', level='success')
    
    send_test_to_students.short_description = 'Send test to course students'


@admin.register(StudentTest)
class StudentTestAdmin(admin.ModelAdmin):
    list_display = ['student', 'test', 'status', 'score', 'submitted_at', 'graded_at']
    search_fields = ['student__first_name', 'student__last_name', 'test__title']
    list_filter = ['status', 'test__course']


@admin.register(ProgressTracking)
class ProgressTrackingAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'topic', 'completion_percentage', 'completed_at']
    search_fields = ['student__first_name', 'student__last_name', 'topic']
    list_filter = ['course', 'completion_percentage']
