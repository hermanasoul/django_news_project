from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Article


class CustomUserCreationForm(UserCreationForm):
    """Кастомная форма регистрации пользователя."""
    
    email = forms.EmailField(
        required=True,
        help_text='Обязательное поле'
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class ArticleForm(forms.ModelForm):
    """Форма для создания и редактирования новостей."""
    
    class Meta:
        model = Article
        fields = ('title', 'content', 'is_published')
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите заголовок'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Введите текст новости',
                'rows': 10
            }),
            'is_published': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        labels = {
            'title': 'Заголовок',
            'content': 'Содержимое',
            'is_published': 'Опубликовать'
        }
        help_texts = {
            'is_published': 'Снимите галочку, чтобы сохранить как черновик'
        }