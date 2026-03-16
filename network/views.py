from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse
from datetime import datetime
from .models import *
from django.contrib.auth.decorators import login_required


def index(request):
    posts = Post.objects.all().order_by('post_time')
    following_users=set()
    liked_posts=set()
    if request.user.is_authenticated:
        following_users = set(Following.objects.filter(user=request.user).values_list('following_users', flat=True))
        liked_posts=set(Like.objects.filter(user=request.user).values_list('liked_post',flat=True))
        #note that post models dont have attribute named comments i am dynamically attaching it
        for post in posts:
            post.comments = Comment.objects.filter(comment_post=post).order_by('-comment_time')


    context={'posts':posts,'following_users':following_users,'liked_posts':liked_posts}
    return render(request, "network/index.html",context)
    
def login_view(request):
    if request.method == "POST":
        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "network/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "network/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "network/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "network/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "network/register.html")

def search_profile(request):
    if request.method=='POST':
        username=request.POST.get('profile')
        users=User.objects.filter(username__icontains=username)
        context={'users':users}
        return render(request,'network/index.html',context)

def add_post(request):
    if request.method=="POST":
        value=request.POST.get("post_data")
        Post.objects.create(post_content=value,owner=request.user)
        ## i want to do some javascript here where we can get alert like post is successful uploaded
        return HttpResponseRedirect(reverse('index'))
    else :
        #here i want javascript to display that post is not uploaded
        return render(request,"network/upload.html")

def edit_post(request,post_id):
    if request.method=='POST':
        content=request.POST.get("post_content")
        post=Post.objects.get(id=post_id)
        post.post_content=content
        post.post_edited=True
        post.save()
    return redirect(request.META.get('HTTP_REFERER', 'index'))

def view_comment(request,post_id):
    if request.method=="POST":
        obj=Post.objects.get(id=post_id)
        value=request.POST.get("index_comment")
        create_comment=Comment(comment_user=request.user,comment_content=value,comment_post=obj)
        create_comment.save()
        return redirect(request.META.get('HTTP_REFERER', 'index'))

def owner_post(request):
    posts=Post.objects.filter(owner=request.user).order_by('-post_time')
    liked_posts=set(Like.objects.filter(user=request.user).values_list('liked_post',flat=True))
    return render(request, "network/index.html",{'posts':posts,'liked_posts':liked_posts})


def view_following_posts(request):
    total_following_users = Following.objects.filter(user=request.user).values_list('following_users', flat=True)
    following_posts = Post.objects.filter(owner__in=total_following_users).order_by('-post_time')
    liked_posts=set(Like.objects.filter(user=request.user).values_list('liked_post',flat=True))
    context={'posts':following_posts,"liked_posts":liked_posts}
    return render(request, "network/index.html", context)


def add_following(request, user_id):
    if request.method=="POST":
        follow_user=User.objects.get(id=user_id)
        Following.objects.create(user=request.user,following_users=follow_user)
    return redirect(request.META.get('HTTP_REFERER', 'index'))

def remove_following(request,user_id):
    if request.method=="POST":
        follow_user=User.objects.get(id=user_id)
        follow_obj=Following.objects.get(user=request.user,following_users=follow_user) 
        follow_obj.delete() 
    return redirect(request.META.get('HTTP_REFERER', 'index'))

def add_liked_post(request,post_id):
    if request.method=='POST':
        post=Post.objects.get(id=post_id)
        post.post_likes+=1
        post.save()
        Like.objects.create(user=request.user,liked_post=post)
    return redirect(request.META.get('HTTP_REFERER', 'index'))

def delete_liked_post(request,post_id):
    if request.method=='POST':
        post=Post.objects.get(id=post_id)
        post.post_likes-=1
        post.save()
        liked_post=Like.objects.get(user=request.user,liked_post=post)
        liked_post.delete()
    return redirect(request.META.get('HTTP_REFERER', 'index'))

def profile(request,user_id):
    user=User.objects.get(id=user_id)
    posts=Post.objects.filter(owner=user)
    following=Following.objects.filter(user=user)
    followers=Following.objects.filter(following_users=user)
    return render(request,"network/profile.html",{'posts':posts,'following':following,'account_info':user,'followers':followers})