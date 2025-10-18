from django.shortcuts import render, get_object_or_404
from .models import Post

# The post_list view handles displaying all posts on the homepage
def post_list(request):
    posts = Post.objects.all()
    return render(request, "post_list.html", {"posts": posts})

# The post_detail view handles displaying a single post's details
def post_detail(request, pk):
    # Fetches one post using its primary key (pk) or returns a 404 if not found
    post = get_object_or_404(Post, pk=pk)
    return render(request, "post_detail.html", {"post": post})
