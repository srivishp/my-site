from django.urls import path
from . import views

urlpatterns = [
    path("", views.starting_page, name="starting-page"),
    path("posts", views.posts, name="posts-page"),
    # Slug, as seen before in Next JS is a dynamic way to route to a specific page like a blog post
    # slug: is built into django (like int: or str:) that ensures the format is correct
    path("posts/<slug: slug>", views.post_detail, name="post-detail-page"),

]
