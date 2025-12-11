from django.views.generic import (
    ListView, 
    DetailView, 
    CreateView, 
    UpdateView, 
    DeleteView
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from .models import Article
from .forms import ArticleForm, CustomUserCreationForm


class ArticleListView(ListView):
    """Список всех опубликованных новостей."""
    
    model = Article
    template_name = 'news/article_list.html'
    context_object_name = 'articles'
    paginate_by = 10
    
    def get_queryset(self):
        """Возвращает только опубликованные новости с фильтрацией."""
        queryset = Article.objects.filter(is_published=True)
        
        # Фильтрация по поисковому запросу
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(content__icontains=search_query)
            )
        
        return queryset.order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        """Добавляем поисковый запрос в контекст."""
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context


class ArticleDetailView(DetailView):
    """Детальная страница новости."""
    
    model = Article
    template_name = 'news/article_detail.html'
    context_object_name = 'article'
    
    def get_queryset(self):
        """Для неавторизованных показываем только опубликованные."""
        if self.request.user.is_authenticated:
            return Article.objects.all()
        return Article.objects.filter(is_published=True)


class ArticleCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    """Создание новой новости."""
    
    model = Article
    form_class = ArticleForm
    template_name = 'news/article_form.html'
    success_message = 'Новость успешно создана!'
    
    def form_valid(self, form):
        """Устанавливаем автора текущего пользователя."""
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('article_detail', kwargs={'pk': self.object.pk})


class ArticleUpdateView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, UpdateView):
    """Редактирование новости."""
    
    model = Article
    form_class = ArticleForm
    template_name = 'news/article_form.html'
    success_message = 'Новость успешно обновлена!'
    
    def test_func(self):
        """Проверяем, что пользователь - автор новости."""
        article = self.get_object()
        return self.request.user == article.author
    
    def get_success_url(self):
        return reverse_lazy('article_detail', kwargs={'pk': self.object.pk})


class ArticleDeleteView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, DeleteView):
    """Удаление новости."""
    
    model = Article
    template_name = 'news/article_confirm_delete.html'
    success_url = reverse_lazy('article_list')
    success_message = 'Новость успешно удалена!'
    
    def test_func(self):
        """Проверяем, что пользователь - автор новости."""
        article = self.get_object()
        return self.request.user == article.author


class CustomLoginView(LoginView):
    """Кастомная страница входа."""
    
    template_name = 'news/login.html'
    authentication_form = AuthenticationForm
    
    def get_success_url(self):
        return reverse_lazy('article_list')


def register(request):
    """Регистрация нового пользователя."""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'news/registration_success.html')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'news/register.html', {'form': form})


def about(request):
    """Страница "О сайте"."""
    return render(request, 'news/about.html')


def home(request):
    """Главная страница."""
    # Последние 5 новостей
    latest_articles = Article.objects.filter(is_published=True).order_by('-created_at')[:5]
    
    # Статистика
    total_articles = Article.objects.filter(is_published=True).count()
    total_authors = Article.objects.values('author').distinct().count()
    
    context = {
        'latest_articles': latest_articles,
        'total_articles': total_articles,
        'total_authors': total_authors,
    }
    
    return render(request, 'news/home.html', context)