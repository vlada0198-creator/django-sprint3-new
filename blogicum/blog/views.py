from django.shortcuts import render, get_object_or_404

from django.utils import timezone

from .models import Category, Post

POSTS_LIMIT = 5


def get_published_posts():
    """Возвращает посты с заполненными связями, отсортированные
       от новых к старым (сортировка задана в Meta модели Post).
    """
    return Post.objects.select_related(
        'category', 'location', 'author'
    ).filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )


def index(request):
    """Главная страница блога."""
    posts = get_published_posts()[:POSTS_LIMIT]
    context = {'posts': posts}
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """Страница конкретного поста."""
    post = get_object_or_404(get_published_posts(), pk=post_id)
    context = {'post': post}
    return render(request, 'blog/post_detail.html', context)


def category_posts(request, category_slug):
    """Страница категории."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    posts = get_published_posts().filter(category=category)
    context = {'category': category, 'posts': posts}
    return render(request, 'blog/category.html', context)
