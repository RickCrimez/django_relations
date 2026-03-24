from django.views.generic import ListView
from django.shortcuts import render

from articles.models import Article, Scope


def articles_list(request):
    template = 'articles/news.html'


    ordering = '-published_at'
    articles = Article.objects.order_by(ordering).prefetch_related(
        'scopes__tag'  # Предзагрузка тегов через промежуточную модель Scope
    )
    context = {'object_list': articles}

    return render(request, template, context)
