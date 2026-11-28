from django.shortcuts import render, get_object_or_404
from django.utils import timezone

from .models import Category, Post

POSTS_LIMIT = 5


def index(request):
    """Главная страница блога."""
    posts = Post.objects.select_related(
        'category', 'location', 'author'
    ).filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    ).order_by('-pub_date')[:POSTS_LIMIT]

    context = {'posts': posts}
    return render(request, 'blog/index.html', context)


def post_detail(request, id):
    """Страница конкретного поста."""
    post = get_object_or_404(
        Post.objects.select_related('category', 'location', 'author'),
        pk=id,
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )
    context = {'post': post}
    return render(request, 'blog/post_detail.html', context)


def category_posts(request, category_slug):
    """Страница категории."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    posts = category.posts.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
    ).order_by('-pub_date')
    context = {'category': category, 'posts': posts}
    return render(request, 'blog/category.html', context)
