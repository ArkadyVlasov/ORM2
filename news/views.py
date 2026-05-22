from django.shortcuts import render
from .models import Article

def news_list(request):
    articles = Article.objects.all().order_by('-published_at')
    return render(request, 'news/index.html', {'news_list': articles})