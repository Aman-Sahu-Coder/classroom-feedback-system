from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from doubts.models import Doubt
from feedback.models import Feedback
from accounts.models import Profile

@login_required
def doubts_api(request):
    profile = Profile.objects.get(user=request.user)
    if profile.is_teacher:
        qs = Doubt.objects.all().order_by('-created_at')
    else:
        qs = Doubt.objects.filter(student=request.user).order_by('-created_at')

    data = []
    for d in qs:
        data.append({
            'id': d.id,
            'title': d.title,
            'description': d.description,
            'student': d.student.username,
            'created_at': d.created_at.strftime('%Y-%m-%d %H:%M'),
            'is_resolved': d.is_resolved,
            'reply': d.reply.answer if hasattr(d, 'reply') else None,
        })
    return JsonResponse({'doubts': data})

@login_required
def feedback_api(request):
    profile = Profile.objects.get(user=request.user)
    if not profile.is_teacher:
        return JsonResponse({'error': 'Forbidden'}, status=403)

    qs = Feedback.objects.all().order_by('-created_at')
    data = []
    for f in qs:
        data.append({
            'id': f.id,
            'message': f.message,
            'rating': f.rating,
            'created_at': f.created_at.strftime('%Y-%m-%d %H:%M'),
        })
    return JsonResponse({'feedback': data})
