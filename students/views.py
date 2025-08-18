# students/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import StudentProfile, SemesterResult

def student_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('student_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'students/login.html', {'form': form})

@login_required
def student_dashboard(request):
    # Ensure the user has a linked StudentProfile
    try:
        student_profile = request.user.studentprofile
    except StudentProfile.DoesNotExist:
        # Handle cases where a user exists but no student profile is linked
        # Maybe redirect to an error page or create a default profile
        return render(request, 'students/no_profile.html', {'message': 'Your student profile could not be found.'})

    # Fetch all results for the logged-in student, ordered by semester number
    semester_results = SemesterResult.objects.filter(student=student_profile).order_by('semester_number')

    context = {
        'student_profile': student_profile,
        'semester_results': semester_results,
    }
    return render(request, 'students/dashboard.html', context)

def student_logout(request):
    logout(request)
    return redirect('login') # Redirect to login page after logout