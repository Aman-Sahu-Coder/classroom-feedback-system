from django import forms
from .models import Doubt, DoubtReply


class DoubtForm(forms.ModelForm):
    class Meta:
        model = Doubt
        fields = ['title', 'description']


class DoubtReplyForm(forms.ModelForm):
    class Meta:
        model = DoubtReply
        fields = ['answer']


class DoubtReplyRatingForm(forms.ModelForm):
    class Meta:
        model = DoubtReply
        fields = ['rating']
