from django.contrib import admin
from django.utils.html import format_html
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """Админ-панель для новостей."""
    
    list_display = (
        'title',
        'author',
        'created_at',
        'updated_at',
        'is_published',
        'short_content',
    )
    
    list_filter = (
        'is_published',
        'created_at',
        'updated_at',
        'author',
    )
    
    search_fields = (
        'title',
        'content',
        'author__username',
    )
    
    list_per_page = 20
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'content', 'author')
        }),
        ('Даты и статус', {
            'fields': ('is_published', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')
    
    def short_content(self, obj):
        """Короткое содержание для отображения в списке."""
        return obj.get_short_content(100)
    
    short_content.short_description = 'Краткое содержание'
    
    def save_model(self, request, obj, form, change):
        """Автоматически устанавливаем автора при создании."""
        if not change:  # Если это создание новой записи
            obj.author = request.user
        super().save_model(request, obj, form, change)
