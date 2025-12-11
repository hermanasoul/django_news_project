from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from news.models import Article


class NewsViewsTestCase(TestCase):
    """Тесты для представлений новостей."""
    
    def setUp(self):
        """Настройка тестовых данных."""
        self.client = Client()
        
        # Создаем тестового пользователя
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )
        
        # Создаем тестовую новость
        self.article = Article.objects.create(
            title='Тестовая новость',
            content='Содержимое тестовой новости',
            author=self.user,
            is_published=True
        )
    
    def test_home_view(self):
        """Тест главной страницы."""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'news/home.html')
    
    def test_article_list_view(self):
        """Тест списка новостей."""
        response = self.client.get(reverse('article_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'news/article_list.html')
        self.assertIn('articles', response.context)
    
    def test_article_detail_view(self):
        """Тест детальной страницы новости."""
        response = self.client.get(
            reverse('article_detail', kwargs={'pk': self.article.pk})
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'news/article_detail.html')
        self.assertEqual(response.context['article'], self.article)
    
    def test_article_create_view_authenticated(self):
        """Тест создания новости авторизованным пользователем."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('article_create'))
        self.assertEqual(response.status_code, 200)
    
    def test_article_create_view_unauthenticated(self):
        """Тест создания новости неавторизованным пользователем."""
        response = self.client.get(reverse('article_create'))
        self.assertEqual(response.status_code, 302)  # Редирект на логин
    
    def test_search_functionality(self):
        """Тест поиска новостей."""
        response = self.client.get(
            reverse('article_list') + '?search=Тестовая'
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.article, response.context['articles'])
    
    def test_about_view(self):
        """Тест страницы "О сайте"."""
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'news/about.html')


class AuthenticationTestCase(TestCase):
    """Тесты аутентификации."""
    
    def setUp(self):
        """Настройка тестовых данных."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_login_view(self):
        """Тест страницы входа."""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
    
    def test_successful_login(self):
        """Тест успешного входа."""
        response = self.client.post(
            reverse('login'),
            {'username': 'testuser', 'password': 'testpass123'}
        )
        self.assertEqual(response.status_code, 302)  # Редирект после успешного входа
    
    def test_register_view(self):
        """Тест страницы регистрации."""
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
    
    def test_successful_registration(self):
        """Тест успешной регистрации."""
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newuser',
                'password1': 'ComplexPass123!',
                'password2': 'ComplexPass123!',
                'email': 'newuser@example.com'
            }
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(User.objects.filter(username='newuser').exists())
