import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_project.settings')
django.setup()

from accounts.models import StudentProfile
from academics.models import Schedule, Grade

def generate_grades():
    print("Generating grades for all students...")
    students = StudentProfile.objects.all()
    created_count = 0

    # Clear old grades to recalculate cleanly
    Grade.objects.all().delete()
    
    for student in students:
        if not student.class_group:
            continue
        
        # Get all unique subjects for this student's group schedule
        subjects = set(Schedule.objects.filter(class_group=student.class_group).values_list('subject_id', flat=True))
        
        for subject_id in subjects:
            # Create a grade for this student and subject
            score = round(random.uniform(2.0, 5.0), 1) # Random score between 2.0 and 5.0
            Grade.objects.create(
                student=student,
                subject_id=subject_id,
                score=score
            )
            created_count += 1

    print(f"Generated {created_count} grades successfully.")

if __name__ == '__main__':
    generate_grades()
