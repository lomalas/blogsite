from django.urls import path, include
from .views import home_page_view, AboutPageView

urlpatterns = [
    path("", home_page_view, name="home"),          # homepage route
    path("about/", AboutPageView.as_view(), name="about"),  # class-based view
    #path("posts/", include("posts.urls")),
]
