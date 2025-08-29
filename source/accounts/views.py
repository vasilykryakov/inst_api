from django.db.models import Q
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.urls import reverse
from django.views import View
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from accounts.forms import RegistrationForm
from accounts.models import InstagramUser, Subscribers
from webapp.models import Post


# Create your views here.


class RegisterView(CreateView):
    model = InstagramUser
    template_name = 'registration.html'
    form_class = RegistrationForm

    def form_valid(self, form):
        self.object = form.save()
        login(self.request, self.object)
        return redirect(self.get_success_url())

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        print(next_url, "next")
        if not next_url:
            next_url = self.request.POST.get('next')
        if not next_url:
            next_url = redirect('webapp:main')
        return next_url


class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request, *args, **kwargs):
        context = {}
        username = self.request.POST.get('username')
        password = self.request.POST.get('password')
        next_url = 'webapp:main'  # self.request.GET.get('next', )
        print(next_url)
        user = authenticate(self.request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(next_url)
        else:
            context['has_error'] = True
        return render(request, 'login.html', context=context)


class LogoutView(View):
    def post(self, request, *args, **kwargs):
        logout(request)
        return redirect('webapp:main')





class UserDetailView(DetailView):
    model = InstagramUser
    context_object_name = 'user'
    template_name = "profile.html"

    def get_context_data(self, **kwargs):
        subscriber = self.request.user
        user = get_object_or_404(InstagramUser, pk=self.kwargs['pk'])
        #is_subscription = Subscribers.objects.filter(
        #    Q(subscriber_user=subscriber) & Q(subscription_user=user))

        context = super(UserDetailView, self).get_context_data(**kwargs)
        context['posts'] = Post.objects.filter(author=user)

        #if is_subscription:
        #    context["is_subscription"] = is_subscription
        return context


class UserUpdateView(UpdateView):
    model = InstagramUser
    form_class = RegistrationForm
    template_name = "registration.html"

    def get_success_url(self):
        return reverse("accounts:profile", kwargs={"pk": self.object.pk})


def subscribe_user(request, pk):
    user = get_object_or_404(InstagramUser, pk=pk)
    subscriber = get_object_or_404(InstagramUser, pk=request.user.pk)
    subscribtion = Subscribers.objects.filter(Q(subscriber_user=subscriber) & Q(subscription_user=user) & Q(is_subscription=True))
    if subscribtion:
        subscribtion.delete()
        subscriber.subscriptions -= 1
        subscriber.save()
        user.subscribers -= 1
        user.save()
    else:
        subscribtion = Subscribers.objects.create(subscriber_user=subscriber, subscription_user=user)
        subscriber.subscriptions += 1
        subscriber.save()
        user.subscribers += 1
        user.save()
        subscribtion.is_subscription = True
        subscribtion.save()
    return HttpResponseRedirect(reverse('accounts:profile', kwargs={"pk": user.pk}))













#class UserUpdateView(UpdateView):
#    model = InstagramUser
#    form_class = RegistrationForm
#    template_name = "registration.html"


