from django.urls import path
from .views import doubt_list, create_doubt, reply_doubt, rate_reply

urlpatterns = [
    path('', doubt_list, name='doubt_list'),
    path('create/', create_doubt, name='create_doubt'),
    path('<int:doubt_id>/reply/', reply_doubt, name='reply_doubt'),
    path('<int:doubt_id>/rate/', rate_reply, name='rate_reply'),  # NEW
]
