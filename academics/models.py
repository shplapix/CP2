from django.db import models
from django.conf import settings

class Subject(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва предмета")
    description = models.TextField(blank=True, verbose_name="Опис")

    class Meta:
        verbose_name = "Предмет"
        verbose_name_plural = "Предмети"

    def __str__(self):
        return self.name

class ClassGroup(models.Model):
    name = models.CharField(max_length=10, verbose_name="Назва групи (напр. КН-21)")
    homeroom_teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='homeroom_classes',
        verbose_name="Куратор группы"
    )
    course_year = models.PositiveIntegerField(default=1, verbose_name="Курс")
    specialty = models.CharField(max_length=150, verbose_name="Специальность", blank=True)

    class Meta:
        verbose_name = "Група"
        verbose_name_plural = "Групи"

    def __str__(self):
        return self.name

class Schedule(models.Model):
    DAYS_OF_WEEK = [
        ('1', 'Понеділок'),
        ('2', 'Вівторок'),
        ('3', 'Середа'),
        ('4', 'Четвер'),
        ('5', 'П\'ятниця'),
    ]
    class_group = models.ForeignKey(ClassGroup, on_delete=models.CASCADE, related_name='schedules', verbose_name="Клас")
    day = models.CharField(max_length=1, choices=DAYS_OF_WEEK, verbose_name="День тижня")
    lesson_number = models.PositiveSmallIntegerField(verbose_name="Номер уроку")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name="Предмет")
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='teaching_schedules', verbose_name="Вчитель")

    class Meta:
        verbose_name = "Урок у розкладі"
        verbose_name_plural = "Розклад"
        ordering = ['day', 'lesson_number']

    def __str__(self):
        return f"{self.class_group} - {self.get_day_display()} - Урок {self.lesson_number}: {self.subject}"

class Grade(models.Model):
    student = models.ForeignKey('accounts.StudentProfile', on_delete=models.CASCADE, related_name='grades', verbose_name="Учень")
    subject = models.ForeignKey('academics.Subject', on_delete=models.CASCADE, verbose_name="Предмет")
    score = models.FloatField(verbose_name="Бал")
    date = models.DateField(auto_now_add=True, verbose_name="Дата")

    class Meta:
        verbose_name = "Оцінка"
        verbose_name_plural = "Оцінки"

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.score}"

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.db.models import Avg

@receiver([post_save, post_delete], sender=Grade)
def update_student_average_score(sender, instance, **kwargs):
    student_profile = instance.student
    avg_dict = Grade.objects.filter(student=student_profile).aggregate(Avg('score'))
    student_profile.average_score = avg_dict['score__avg'] or 0.0
    student_profile.save()
