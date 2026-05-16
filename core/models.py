from django.db import models

class ApplicantPage(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок ссылки (Условия, Документы и т.д.)")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="URL-адрес")
    content = models.TextField(verbose_name="Содержимое страницы")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок сортировки")

    class Meta:
        verbose_name = "Страница для абитуриента"
        verbose_name_plural = "Информация для абитуриентов"
        ordering = ['order']

    def __str__(self):
        return self.title
