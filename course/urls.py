from django.urls import path
from . import views

app_name = 'course'

urlpatterns = [
    path('', views.display_course, name='display_course'),
    path('course_detail/<int:pk>/', views.course_detail, name='course_detail'),
]