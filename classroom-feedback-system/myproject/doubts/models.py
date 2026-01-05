from django.db import models
from django.contrib.auth.models import User


class Doubt(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doubts')
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} by {self.student.username}"


class DoubtReply(models.Model):
    doubt = models.OneToOneField(Doubt, on_delete=models.CASCADE, related_name='reply')
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='replies')
    answer = models.TextField()
    rating = models.IntegerField(null=True, blank=True)  # 0–5 rating given by student
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reply to {self.doubt.title}"
