from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.models import Profile
from .models import Doubt, DoubtReply
from .forms import DoubtForm, DoubtReplyForm, DoubtReplyRatingForm


@login_required
def create_doubt(request):
    profile = Profile.objects.get(user=request.user)
    if not profile.is_student:
        return redirect('dashboard')  # simple access control

    if request.method == 'POST':
        form = DoubtForm(request.POST)
        if form.is_valid():
            doubt = form.save(commit=False)
            doubt.student = request.user
            doubt.save()
            messages.success(request, "Doubt created successfully.")
            return redirect('dashboard')
    else:
        form = DoubtForm()
    return render(request, 'create_doubt.html', {'form': form})


@login_required
def doubt_list(request):
    profile = Profile.objects.get(user=request.user)
    if profile.is_teacher:
        doubts = Doubt.objects.all().order_by('-created_at')
    else:
        doubts = Doubt.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'doubt_list.html', {'doubts': doubts, 'profile': profile})


@login_required
def reply_doubt(request, doubt_id):
    profile = Profile.objects.get(user=request.user)
    if not profile.is_teacher:
        return redirect('dashboard')

    doubt = get_object_or_404(Doubt, id=doubt_id)

    if request.method == 'POST':
        form = DoubtReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.doubt = doubt
            reply.teacher = request.user
            reply.save()
            doubt.is_resolved = True
            doubt.save()
            messages.success(request, "Reply saved and doubt marked as resolved.")
            return redirect('doubt_list')
    else:
        # If reply already exists, show it (simple UX)
        if hasattr(doubt, 'reply'):
            form = DoubtReplyForm(instance=doubt.reply)
        else:
            form = DoubtReplyForm()
    return render(request, 'reply_doubt.html', {'form': form, 'doubt': doubt})


@login_required
def rate_reply(request, doubt_id):
    """Allow the student to rate the teacher's reply (0–5)."""
    profile = Profile.objects.get(user=request.user)
    if not profile.is_student:
        return redirect('dashboard')

    doubt = get_object_or_404(Doubt, id=doubt_id, student=request.user)

    # ensure the doubt actually has a reply
    if not hasattr(doubt, 'reply'):
        messages.error(request, "This doubt has no reply to rate yet.")
        return redirect('doubt_list')

    reply = doubt.reply

    if request.method == 'POST':
        form = DoubtReplyRatingForm(request.POST, instance=reply)
        if form.is_valid():
            rating = form.cleaned_data.get('rating')
            if rating is not None and (rating < 0 or rating > 5):
                messages.error(request, "Rating must be between 0 and 5.")
                return render(request, 'rate_reply.html', {'form': form, 'doubt': doubt})
            form.save()
            messages.success(request, "Rating saved.")
            return redirect('dashboard')
    else:
        form = DoubtReplyRatingForm(instance=reply)

    return render(request, 'rate_reply.html', {'form': form, 'doubt': doubt})
