from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('doubts/', views.doubts_api, name='doubts_api'),
    path('feedback/', views.feedback_api, name='feedback_api'),
]
