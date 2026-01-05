from django.urls import path
from .views import *

urlpatterns = [
    path('submit/', submit_feedback, name='submit_feedback'),
    path('all/', feedback_list, name='feedback_list'),
]
