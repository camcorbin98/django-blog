from django.db import models
from django.contrib.auth.models import User

# Create your models here.
# Structured Query Language
# CREATE TABLE expense (

# id INTEGER PRIMARY
# name VARCHAR(100),
# ....
#)

class Post(models.Model):
    title = models.CharField(max_length=128)
    subtitle = models.CharField(max_length=128)
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

def _str_(self): # To String -> "Hello world by admin"
    return f"{self.title} by {self.author}"