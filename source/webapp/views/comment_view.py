from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from accounts.models import InstagramUser, Subscribers
from django.shortcuts import redirect, get_object_or_404

from webapp.forms.comment_form import CommentForm
from webapp.models import Comment, Post


class CommentCreateView(CreateView):
    model = Comment
    form_class = CommentForm
    template_name = "posts/post_view.html"

    def dispatch(self, request, *args, **kwargs):
        return super(CommentCreateView, self).dispatch(request, *args, **kwargs)


    def form_valid(self, form):
        post = get_object_or_404(Post, pk=self.kwargs['pk'])
        user = get_object_or_404(InstagramUser, pk=self.request.user.pk)
        form.instance.post_id = post.pk
        form.instance.author = user
        post.comment_count += 1
        post.save()
        return super().form_valid(form)


    def get_success_url(self):
        return reverse("webapp:post_detail", kwargs={"pk": self.object.post_id})
