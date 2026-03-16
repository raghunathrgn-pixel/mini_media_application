
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path('search_profile',views.search_profile,name='search_profile'),
    path("add_post",views.add_post,name="add_post"),
    path("edit_post/<int:post_id>",views.edit_post,name="edit_post"),
    path("view_comment/<int:post_id>",views.view_comment,name="view_comment"),
    path("users_post",views.owner_post,name="owner_post"),
    path("view_following",views.view_following_posts,name="view_following"),
    path("add_following/<int:user_id>",views.add_following,name="add_following"),
    path("remove_following/<int:user_id>",views.remove_following,name="remove_following"),
    path("add_liked_post/<int:post_id>",views.add_liked_post,name='add_liked_post'),
    path("delete_liked_post/<int:post_id>",views.delete_liked_post,name='delete_liked_post'),
    path("profile/<int:user_id>",views.profile,name="profile"),
]
