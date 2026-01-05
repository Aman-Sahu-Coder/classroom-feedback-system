from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import IntegrityError
from .forms import RegisterForm, LoginForm
from .models import Profile
from doubts.models import Doubt
from feedback.models import Feedback
import re


def is_strong_password(password):
    # Must be at least 8 chars, one lowercase, one uppercase, one digit, one special char
    regex = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$'
    return re.match(regex, password)


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            confirm_password = form.cleaned_data['confirm_password']
            is_student = form.cleaned_data.get('is_student', False)
            is_teacher = form.cleaned_data.get('is_teacher', False)

            # 1) username already taken
            if User.objects.filter(username__iexact=username).exists():
                messages.error(request, "Username is already taken, use another username.")
                return render(request, 'register.html', {'form': form})

            # 2) passwords must match
            if password != confirm_password:
                messages.error(request, "Passwords do not match.")
                return render(request, 'register.html', {'form': form})

            # 3) strong password check
            if not is_strong_password(password):
                messages.error(
                    request,
                    "Password must be at least 8 characters long and include "
                    "an uppercase letter, a lowercase letter, a number and a special symbol."
                )
                return render(request, 'register.html', {'form': form})

            # 4) create user and profile (extra safety for unique username)
            try:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password
                )
            except IntegrityError:
                # In case the username slipped through the filter for any reason
                messages.error(request, "Username is already taken, use another username.")
                return render(request, 'register.html', {'form': form})

            Profile.objects.create(
                user=user,
                is_student=is_student,
                is_teacher=is_teacher,
            )
            messages.success(request, "Account created successfully. Please log in.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user is not None:
                login(request, user)
                messages.success(request, "Logged in successfully.")
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "Logged out.")
    return redirect('login')


@login_required
def dashboard_view(request):
    # Get profile and branch dashboard based on role
    profile = Profile.objects.get(user=request.user)
    context = {'profile': profile}

    if profile.is_student:
        # Student sees own doubts and simple stats
        student_doubts = Doubt.objects.filter(student=request.user).order_by('-created_at')
        context['doubts'] = student_doubts
        context['total_doubts'] = student_doubts.count()

    if profile.is_teacher:
        # Teacher sees all unresolved doubts + feedback
        pending_doubts = Doubt.objects.filter(is_resolved=False).order_by('-created_at')
        all_feedback = Feedback.objects.all().order_by('-created_at')
        context['pending_doubts'] = pending_doubts
        context['feedback_list'] = all_feedback

    return render(request, 'dashboard.html', context)


def forget_pass(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        try:
            u = User.objects.get(username=username)
            # store the username in the session
            request.session['fp_user'] = u.username
            return redirect('new_password')
        except User.DoesNotExist:
            messages.error(request, "User not found. Please check the username.")
            return render(request, 'forget_pass.html')
    return render(request, 'forget_pass.html')


def new_password(request):
    username = request.session.get('fp_user')  # data from the session storage
    if username is None:
        messages.error(request, "Session expired. Please enter username again.")
        return redirect('forget_pass')

    u = User.objects.get(username=username)  # get user from the database

    if request.method == 'POST':
        new_pass = request.POST.get('password')  # user enters the new password

        # Strong password check
        if not is_strong_password(new_pass):
            messages.error(
                request,
                "Password must be at least 8 characters long and include "
                "an uppercase letter, a lowercase letter, a number and a special symbol."
            )
            return render(request, 'new_password.html')

        # Compare new password with old password
        if u.check_password(new_pass):
            messages.error(request, "New password cannot be the same as the old password.")
            return render(request, 'new_password.html')

        u.set_password(new_pass)
        u.save()
        # remove from session
        if 'fp_user' in request.session:
            del request.session['fp_user']

        messages.success(request, "Password changed successfully. Please log in.")
        return redirect('login')

    return render(request, 'new_password.html')
