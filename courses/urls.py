from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('course/<int:pk>/', views.course_detail, name='course_detail'),  # Changed to 'pk'
    path('course/<int:pk>/enroll/', views.enroll_course, name='enroll_course'),  # Changed to 'pk'
]