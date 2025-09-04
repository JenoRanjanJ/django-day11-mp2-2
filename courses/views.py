from django.shortcuts import render, get_object_or_404, redirect  # Added redirect import
from django.contrib.auth.decorators import login_required
from .models import Course, Enrollment, Progress

def course_list(request):
    courses = Course.objects.filter(is_published=True)
    return render(request, 'courses/list.html', {'courses': courses})

def course_detail(request, pk):  # Changed parameter to pk
    course = get_object_or_404(Course, id=pk, is_published=True)
    is_enrolled = False
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(student=request.user, course=course).exists()
    return render(request, 'courses/detail.html', {'course': course, 'is_enrolled': is_enrolled})

@login_required
def enroll_course(request, pk):  # Changed parameter to pk
    course = get_object_or_404(Course, id=pk, is_published=True)
    enrollment, created = Enrollment.objects.get_or_create(student=request.user, course=course)
    return redirect('course_detail', pk=course.id)  # Fixed redirect parameter

def home_view(request):
    return render(request, 'home.html')

def course_list(request):
    courses = Course.objects.filter(is_published=True)
    return render(request, 'courses/list.html', {'courses': courses})