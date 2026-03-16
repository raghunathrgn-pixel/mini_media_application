from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone

class User(AbstractUser):
    img=models.ImageField(upload_to='profile_images/', default='profile_images/default_profile.jpg', null=True, blank=True)


class Post(models.Model):
    owner=models.ForeignKey(User,on_delete=models.CASCADE)
    post_content = models.CharField(max_length=1024)
    post_time = models.DateTimeField(auto_now=True)
    post_likes = models.IntegerField(default=0)
    post_edited = models.BooleanField(default=False)

    def __str__(self):
        return f'This post was {"edited" if self.post_edited else "posted"} on {self.post_time.strftime("%B %d, %Y at %I:%M %p")}'


class Comment(models.Model):
    comment_user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment_content = models.CharField(max_length=256)
    comment_likes = models.IntegerField(default=0)
    comment_edited = models.BooleanField(default=False)
    comment_time = models.DateTimeField(auto_now_add=True)
    comment_post = models.ForeignKey(Post, on_delete=models.CASCADE)

    def time_since_posted(self):
        now = timezone.now()
        time_diff = now - self.comment_time
        minutes = time_diff.total_seconds() // 60

        if minutes < 1:
            return "Just now"
        elif minutes < 60:
            return f"{int(minutes)} minutes ago"
        elif minutes < 1440:
            hours = minutes // 60
            return f"{int(hours)} hours ago"
        else:
            days = minutes // 1440
            return f"{int(days)} days ago"

    def __str__(self):
        return f'Commented by {self.comment_user.username}, {self.time_since_posted()} with {self.comment_likes} likes'


class Following(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='follower')
    following_users = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following',null=True)

    def __str__(self):
        return f'{self.user.username} follows {self.following_users.username}'


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    liked_post = models.ForeignKey(Post, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user.username} liked the post posted by {self.liked_post.user.username}'

class Bookmark(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    marked_post=models.ForeignKey(Post,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user.username} maked the a post of {self.marked_post.owner}'