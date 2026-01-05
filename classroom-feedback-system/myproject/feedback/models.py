from django.db import models

class Feedback(models.Model):
    message = models.TextField()
    rating = models.IntegerField(null=True, blank=True)  # 1-5 optional
    created_at = models.DateTimeField(auto_now_add=True)

    # No user field: anonymous
    def __str__(self):
        return f"Feedback #{self.id}"
