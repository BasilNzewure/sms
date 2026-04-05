from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('register/', views.student_registration, name='student_registration'),
    path('activate/<uidb64>/<token>/', views.activate_account, name='activate_account'),
    path('login/', views.student_login, name='student_login'),
    path('logout/', views.student_logout, name='student_logout'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('profile/', views.student_profile, name='student_profile'),
    path('download-test/<int:test_id>/', views.download_test, name='download_test'),
    path('submit-test/<int:test_id>/', views.submit_test, name='submit_test'),
    path('results/', views.view_results, name='view_results'),
    path('get-batches/', views.get_batches_by_course, name='get_batches'),
]
