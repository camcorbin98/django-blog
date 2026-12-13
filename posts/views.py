from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from django.urls import reverse_lazy
from .models import Post, Comment
from django.shortcuts import get_object_or_404


class PostListView(ListView):
    template_name = "postsTemplates/lists.html"
    model = Post
    context_object_name = "posts"


class PostDetailView(DetailView):
    template_name = "postsTemplates/detail.html"
    model = Post
    context_object_name = "post"


class PostCreateView(LoginRequiredMixin, CreateView):
    template_name = "postsTemplates/new.html"
    model = Post
    fields = ["title", "subtitle", "body"]

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    template_name = "postsTemplates/edit.html"
    model = Post
    fields = ["title", "subtitle", "body"]

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    template_name = "postsTemplates/delete.html"
    model = Post
    success_url = reverse_lazy("post_list")

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author


class PostDraftListView(LoginRequiredMixin, ListView):
    template_name = "postsTemplates/drafts.html"
    model = Post
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.filter(status__name="Draft")


class PostArchivedListView(LoginRequiredMixin, ListView):
    template_name = "postsTemplates/archived.html"
    model = Post
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.filter(status__name="Archived")

class CommentCreateView(LoginRequiredMixin, CreateView):
    template_name = "postsTemplates/comment.html"
    model = Comment
    fields = ["body"]

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.post = get_object_or_404(
            Post, pk=self.kwargs["pk"]
        )
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("post_detail", args=[self.kwargs["pk"]])