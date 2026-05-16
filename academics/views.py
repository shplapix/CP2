from django.shortcuts import render, get_object_or_404
from .models import ClassGroup, Schedule
from accounts.models import StudentProfile


def course_list(request):
    """Список курсів (1-4) для вибору розкладу."""
    courses = [1, 2, 3, 4]
    return render(request, 'academics/course_list.html', {
        'courses': courses,
        'section': 'schedule',
        'title': 'Розклад уроків — виберіть курс',
    })


def course_groups(request, course_year):
    """Групи певного курсу для розкладу."""
    groups = ClassGroup.objects.filter(course_year=course_year).order_by('name')
    return render(request, 'academics/course_groups.html', {
        'groups': groups,
        'course_year': course_year,
        'section': 'schedule',
        'title': f'Розклад — {course_year} курс',
    })


def group_schedule(request, group_id):
    """Розклад конкретної групи."""
    group = get_object_or_404(ClassGroup, pk=group_id)
    days = ['1', '2', '3', '4', '5']
    day_names = {
        '1': 'Понеділок', '2': 'Вівторок', '3': 'Середа',
        '4': 'Четвер', '5': 'П\'ятниця',
    }
    schedule_by_day = []
    for day in days:
        lessons = Schedule.objects.filter(
            class_group=group, day=day
        ).select_related('subject', 'teacher', 'teacher__teacher_profile').order_by('lesson_number')
        schedule_by_day.append({
            'day': day,
            'day_name': day_names[day],
            'lessons': lessons,
        })
    return render(request, 'academics/group_schedule.html', {
        'group': group,
        'schedule_by_day': schedule_by_day,
        'title': f'Розклад — {group.name}',
    })


# ────── Scholarship ──────

def scholarship_course_list(request):
    """Курси для стипендіальних списків."""
    courses = [1, 2, 3, 4]
    return render(request, 'academics/course_list.html', {
        'courses': courses,
        'section': 'scholarship',
        'title': 'Стипендіальні списки — виберіть курс',
    })


def scholarship_course_groups(request, course_year):
    """Групи певного курсу для стипендій."""
    groups = ClassGroup.objects.filter(course_year=course_year).order_by('name')
    return render(request, 'academics/course_groups.html', {
        'groups': groups,
        'course_year': course_year,
        'section': 'scholarship',
        'title': f'Стипендії — {course_year} курс',
    })


def scholarship_group(request, group_id):
    """Стипендіальний список конкретної групи."""
    group = get_object_or_404(ClassGroup, pk=group_id)
    students = StudentProfile.objects.filter(
        class_group=group
    ).select_related('user').order_by('-average_score', 'user__last_name')

    SCHOLARSHIP_LIMIT = 10

    # Mark who gets scholarship (score > 4, max 10 students)
    scholarship_count = 0
    enriched = []
    for sp in students:
        status = 'normal'
        if sp.average_score < 2.0:
            status = 'expulsion'
        elif sp.average_score >= 4.0 and scholarship_count < SCHOLARSHIP_LIMIT:
            status = 'scholarship'
            scholarship_count += 1
        enriched.append({'profile': sp, 'status': status})

    return render(request, 'academics/scholarship_group.html', {
        'group': group,
        'students': enriched,
        'scholarship_count': scholarship_count,
        'title': f'Стипендіальний список — {group.name}',
    })
