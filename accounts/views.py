from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, StudentProfileForm, InstructorProfileForm
from .models import StudentProfile, InstructorProfile
from django.contrib.auth import logout
from django.shortcuts import redirect
def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data.get('role')
            
            # Delete the default StudentProfile if instructor is selected
            if role == 'instructor':
                StudentProfile.objects.filter(user=user).delete()
                InstructorProfile.objects.create(user=user)
            
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def dashboard(request):
    # This should only handle GET requests
    if request.method != 'GET':
        return redirect('dashboard')  # Redirect if not GET
    
    context = {}
    if hasattr(request.user, 'student_profile'):
        context['profile'] = request.user.student_profile
        context['role'] = 'student'
    elif hasattr(request.user, 'instructor_profile'):
        context['profile'] = request.user.instructor_profile
        context['role'] = 'instructor'
    else:
        return redirect('profile')
    
    return render(request, 'accounts/dashboard.html', context)

@login_required
def profile(request):
    if hasattr(request.user, 'student_profile'):
        profile = request.user.student_profile
        form_class = StudentProfileForm
    elif hasattr(request.user, 'instructor_profile'):
        profile = request.user.instructor_profile
        form_class = InstructorProfileForm
    else:
        return redirect('signup')
    
    if request.method == 'POST':
        form = form_class(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = form_class(instance=profile)
    
    return render(request, 'accounts/profile.html', {'form': form})

def custom_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('course_list')
    else:
        # For GET requests, show a confirmation page or redirect
        return render(request, 'registration/logout_confirm.html')
