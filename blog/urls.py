from django.urls import path
from .views import post_list, post_detail

urlpatterns = [
    # URL for an individual post (e.g., /post/1/)
    path("post/<int:pk>/", post_detail, name="post_detail"),
    path("", post_list, name="posts"),
]
