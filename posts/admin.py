from django.contrib import admin
from .models import Post, Status, Comment

admin.site.register([Post, Status, Comment])

