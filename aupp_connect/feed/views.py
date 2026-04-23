from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST
from .models import Post, Like, Comment, Profile
from .forms import AuppSignupForm, PostForm, CommentForm, ProfileForm


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('feed')
    if request.method == 'POST':
        form = AuppSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome to AUPP Connect!')
            return redirect('feed')
    else:
        form = AuppSignupForm()
    return render(request, 'feed/signup.html', {'form': form})


@login_required
def feed_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('feed')
    else:
        form = PostForm()

    posts = Post.objects.select_related('user', 'user__profile').prefetch_related('likes', 'comments')[:50]
    liked_ids = set(Like.objects.filter(user=request.user, post__in=posts).values_list('post_id', flat=True))
    return render(request, 'feed/feed.html', {
        'form': form,
        'posts': posts,
        'liked_ids': liked_ids,
    })


@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    return redirect(request.META.get('HTTP_REFERER', 'feed'))


@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.user != request.user:
        return HttpResponseForbidden("You can't delete this post.")
    post.delete()
    messages.success(request, 'Post deleted.')
    return redirect(request.META.get('HTTP_REFERER', 'feed'))


@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    form = CommentForm(request.POST)
    if form.is_valid():
        c = form.save(commit=False)
        c.user = request.user
        c.post = post
        parent_id = request.POST.get('parent_id')
        if parent_id:
            c.parent = get_object_or_404(Comment, id=parent_id, post=post)
        c.save()
    return redirect(request.META.get('HTTP_REFERER', 'feed'))


@login_required
def profile_view(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)
    posts = Post.objects.filter(user=profile_user).prefetch_related('likes', 'comments')
    liked_ids = set(Like.objects.filter(user=request.user, post__in=posts).values_list('post_id', flat=True))
    return render(request, 'feed/profile.html', {
        'profile_user': profile_user,
        'posts': posts,
        'liked_ids': liked_ids,
        'is_me': profile_user == request.user,
    })


@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('profile', user_id=request.user.id)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'feed/edit_profile.html', {'form': form})
