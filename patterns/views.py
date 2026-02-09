from django.shortcuts import render, get_object_or_404
from .models import Category, Pattern

def pattern_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    patterns = Pattern.objects.filter(available=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        patterns = patterns.filter(category=category)
    return render(request,
                  'patterns/pattern/list.html',
                  {'category': category,
                   'categories': categories,
                   'patterns': patterns})

def pattern_detail(request, id, slug):
    pattern = get_object_or_404(Pattern,
                                    id=id,
                                    slug=slug,
                                    available=True)
    return render(request,
                  'patterns/pattern/detail.html',
                  {'pattern': pattern})
