from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.models import Profile
from .forms import FeedbackForm
from .models import Feedback


@login_required
def submit_feedback(request):
    # Both students and teachers may submit anonymous feedback if you want.
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            rating = form.cleaned_data.get('rating')

            # If rating provided, it must be between 0 and 5
            if rating is not None and (rating < 0 or rating > 5):
                messages.error(request, "Rating must be between 0 and 5.")
                return render(request, 'submit_feedback.html', {'form': form})

            form.save()  # no user, anonymous
            messages.success(request, "Feedback submitted successfully.")
            return redirect('dashboard')
    else:
        form = FeedbackForm()
    return render(request, 'submit_feedback.html', {'form': form})


@login_required
def feedback_list(request):
    profile = Profile.objects.get(user=request.user)
    if not profile.is_teacher:
        return redirect('dashboard')
    feedback_list = Feedback.objects.all().order_by('-created_at')
    return render(request, 'feedback_list.html', {'feedback_list': feedback_list})
