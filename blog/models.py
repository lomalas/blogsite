from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User  # Import Django's built-in user model

# The Post model represents an individual blog entry in the database
class Post(models.Model):
    # The title of the blog post
    title = models.CharField(max_length=200)

    # The author field links each post to a registered user.
    # The on_delete=models.CASCADE ensures that if a user is deleted,
    # all their related posts are also removed.
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )

    # The body contains the main text content of the post
    body = models.TextField()

    def __str__(self):
        # When printed in admin or the shell, show the title instead of the object reference
        return self.title

    def get_absolute_url(self):
        # Returns the URL to access a specific post's detail page
        # This is used in templates to link from the home page to each post
        return reverse("post_detail", kwargs={"pk": self.pk})
