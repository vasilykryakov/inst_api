from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect, JsonResponse
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from accounts.models import InstagramUser, Subscribers
from webapp.forms import PostForm, SimpleSearchForm
from webapp.forms.comment_form import CommentForm
from webapp.models import Post, Comment
from django.urls import reverse, reverse_lazy
from django.shortcuts import redirect, get_object_or_404
from django.db.models import Q




class PostsView(ListView):
    model = Post
    template_name = "posts/index.html"
    ordering = ['-created_at']

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseRedirect(reverse('accounts:login'))
        self.comment = CommentForm(self.request.GET)
        if self.comment.is_valid():
            self.text = self.comment.cleaned_data['text']
        self.search = SimpleSearchForm(self.request.GET)
        if self.search.is_valid():
            self.search = self.search.cleaned_data['search']

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        if self.search:
            username = InstagramUser.objects.filter(username__icontains=self.search)
            if username:
                return username
            email = InstagramUser.objects.filter(email__icontains=self.search)
            if email:
                return email
            firstname = InstagramUser.objects.filter(first_name__icontains=self.search)
            if firstname:
                return firstname


    def get_context_data(self, **kwargs):


        context = super().get_context_data(**kwargs)
        context['search_form'] = SimpleSearchForm(self.request.GET)
        context['comment'] = self.comment

        if self.get_queryset():
            context['users'] = self.get_queryset().all()
        else:
            subscriber = get_object_or_404(InstagramUser, pk=self.request.user.pk)
            subscribtions = Subscribers.objects.filter(Q(subscriber_user=subscriber))
            posts = []
            for sub in subscribtions:
                posts.append(Post.objects.filter(author=sub.subscription_user))
            posts = sorted(posts, key=lambda post: post[0].created_at, reverse=True)

            context['posts'] = posts
        return context


class PostView(DetailView):
    template_name = 'posts/post_view.html'
    model = Post
    context_object_name = 'post'

    def get_context_object_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = get_object_or_404(Post, pk=self.kwargs['pk'])

        user = get_object_or_404(InstagramUser, pk=post.author.pk)
        context['comments'] = post.comments
        context['user'] = user
        return context


class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = "posts/create_post.html"

    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = get_object_or_404(InstagramUser, pk=self.request.user.pk)
        form.instance.author = self.request.user
        form.instance.save()
        user.posts += 1
        user.save()
        return redirect('webapp:main')


class PostUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = "posts/edit_post.html"

    def get_success_url(self):
        return reverse('webapp:post_detail', kwargs={"pk": self.object.pk})


class PostDeleteView(DeleteView):
    model = Post
    context_object_name = 'post'
    template_name = 'posts/delete.html'
    success_url = reverse_lazy("webapp:main")

    def form_valid(self, form):
        post = get_object_or_404(Post, pk=self.kwargs['pk'])
        post.delete()
        user = get_object_or_404(InstagramUser, pk=self.request.user.pk)
        user.posts -= 1
        user.save()
        return redirect('webapp:main')



class LikeView(LoginRequiredMixin, View):
    def get(self, request, pk, *args, **kwargs):
        post = get_object_or_404(Post, pk=pk)
        if request.user in post.likes.all():
            post.likes.remove(request.user)
            post.like_count -= 1
        else:
            post.likes.add(request.user)
            post.like_count += 1
        post.save()
        return JsonResponse({"pk": post.pk, "like_count": post.like_count})



#def put_like(request, pk):
#    post = get_object_or_404(Post, pk=pk)
#    user = get_object_or_404(InstagramUser, pk = request.user.pk)


    #is_liked = Like_Post.objects.filter(Q(user=user.pk) & Q(post=post.pk))
    #if not is_liked:
    #    like = Like_Post.objects.create(user_id=user.id, post_id=post.id)
    #    like.save()
    #    post.like_count += 1
    #    post.save()
    #    return JsonResponse({"pk": post.pk, "like_count": post.like_count})
    #else:
    #    is_liked.delete()
    #    post.like_count -= 1
    #    post.save()
    #    return JsonResponse({"pk": post.pk, "like_count": post.like_count})
