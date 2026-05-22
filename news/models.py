from django.db import models
from django.core.exceptions import ValidationError

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Название")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"


class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    text = models.TextField(verbose_name="Текст новости")
    published_at = models.DateTimeField(verbose_name="Дата публикации", auto_now_add=True)
    image = models.ImageField(upload_to='articles/', null=True, blank=True, verbose_name="Изображение")  

    tags = models.ManyToManyField(Tag, through='Scope', related_name='articles', blank=True, verbose_name="Теги")
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ['-published_at']


class Scope(models.Model):  # Было NewsTag
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name="Статья", related_name='scopes')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, verbose_name="Тег", related_name='scopes')
    is_main = models.BooleanField(default=False, verbose_name="Основной тег")

    class Meta:
        verbose_name = "Тематика статьи"
        verbose_name_plural = "Тематики статьи"
        # Гарантируем, что одна статья не может быть дважды привязана к одному тегу
        unique_together = [['article', 'tag']]

    def __str__(self):
        return f"{self.article.title} - {self.tag.name} ({'основной' if self.is_main else 'дополнительный'})"