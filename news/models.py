from django.db import models
from django.utils import timezone

class News(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Текст новини")
    image = models.ImageField(upload_to='news/', blank=True, null=True, verbose_name="Зображення")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата публікації")

    class Meta:
        verbose_name = "Новина"
        verbose_name_plural = "Новини"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

class Announcement(models.Model):
    text = models.TextField(verbose_name="Текст оголошення")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    is_active = models.BooleanField(default=True, verbose_name="Активне")

    class Meta:
        verbose_name = "Оголошення"
        verbose_name_plural = "Оголошення"
        ordering = ['-created_at']

    def __str__(self):
        return self.text[:50]
