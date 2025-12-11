from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Article(models.Model):
    """Модель для новостей."""
    
    title = models.CharField(
        max_length=200,
        verbose_name='Заголовок',
        help_text='Введите заголовок новости'
    )
    
    content = models.TextField(
        verbose_name='Содержимое',
        help_text='Введите текст новости'
    )
    
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='articles',
        verbose_name='Автор'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    
    is_published = models.BooleanField(
        default=True,
        verbose_name='Опубликовано'
    )
    
    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        """Возвращает URL для доступа к деталям новости."""
        return reverse('article_detail', kwargs={'pk': self.pk})
    
    def get_short_content(self, length=150):
        """Возвращает укороченное содержимое."""
        if len(self.content) > length:
            return self.content[:length] + '...'
        return self.content
