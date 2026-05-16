from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    is_student = models.BooleanField(default=False, verbose_name="Учень")
    is_teacher = models.BooleanField(default=False, verbose_name="Вчитель")
    
    def __str__(self):
        name = self.get_full_name()
        return name if name else self.username

class TeacherProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='teacher_profile')
    patronymic = models.CharField(max_length=100, verbose_name="По батькові", blank=True)
    birth_year = models.IntegerField(verbose_name="Рік народження", null=True, blank=True)
    position = models.CharField(max_length=100, verbose_name="Посада", blank=True)
    subjects = models.ManyToManyField('academics.Subject', verbose_name="Предмети викладання", blank=True)
    bio = models.TextField(verbose_name="Про себе", blank=True)
    photo = models.ImageField(upload_to='teachers/', blank=True, null=True, verbose_name="Фото")

    class Meta:
        verbose_name = "Профіль вчителя"
        verbose_name_plural = "Профілі вчителів"

    def __str__(self):
        return f"Викладач: {self.user.last_name} {self.user.first_name} {self.patronymic}".strip()

class StudentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='student_profile')
    patronymic = models.CharField(max_length=100, verbose_name="По батькові", blank=True)
    birth_date = models.DateField(verbose_name="Дата народження", null=True, blank=True)
    specialty = models.CharField(max_length=200, verbose_name="Спеціальність", blank=True)
    course_year = models.PositiveIntegerField(verbose_name="Курс навчання", default=1)
    class_group = models.ForeignKey('academics.ClassGroup', on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Група")
    average_score = models.FloatField(default=0.0, verbose_name="Средний балл")
    
    class Meta:
        verbose_name = "Профіль учня"
        verbose_name_plural = "Профілі учнів"

    def __str__(self):
        return f"Учень: {self.user.get_full_name()}"
