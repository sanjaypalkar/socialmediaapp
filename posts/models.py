from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField(max_length=280)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author.username}: {self.content[:20]}..."
    
class Comment(models.Model):
# We use target_post here so Python never confuses it with the Post class!
        target_post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
        author = models.ForeignKey(User, on_delete=models.CASCADE)
        text = models.TextField(max_length=150)
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return f"Comment by {self.author.username} on Post {self.target_post.id}"