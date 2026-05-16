import os
import django
import random

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_project.settings")
django.setup()

from accounts.models import TeacherProfile
from django.conf import settings

def assign_photos():
    teachers = list(TeacherProfile.objects.all())
    
    male_photos = [
        'andriy_teacher.jpg', 'sergiy_teacher.jpg',
        'teacher_fixed_050c75_male.jpg', 'teacher_fixed_453357_male.jpg', 
        'teacher_fixed_6614e8_male.jpg', 'teacher_fixed_a1b029_male.jpg',
        'teacher_gen5_0_male.jpg', 'teacher_m_0.jpg', 'teacher_m_1.jpg', 
        'teacher_m_2.jpg', 'teacher_m_3.jpg', 'teacher_m_4.jpg', 'teacher_m_5.jpg'
    ]
    female_photos = [
        'natalia_teacher.jpg', 'teacher_fixed_0f8f6b_female.jpg', 
        'teacher_fixed_5c9338_female.jpg', 'teacher_fixed_65fa0e_female.jpg', 
        'teacher_fixed_7aedff_female.jpg', 'teacher_gen5_0_female.jpg', 
        'teacher_gen5_1_female.jpg', 'teacher_gen5_2_female.jpg',
        'teacher_f_0.jpg', 'teacher_f_1.jpg', 'teacher_f_2.jpg', 
        'teacher_f_3.jpg', 'teacher_f_4.jpg', 'teacher_f_5.jpg'
    ]
    
    random.shuffle(male_photos)
    random.shuffle(female_photos)
    
    m_idx = 0
    f_idx = 0
    
    for profile in teachers:
        is_female = profile.patronymic.endswith('на') or profile.patronymic.endswith('а')
        
        if is_female:
            photo = female_photos[f_idx % len(female_photos)]
            f_idx += 1
        else:
            photo = male_photos[m_idx % len(male_photos)]
            m_idx += 1
            
        profile.photo = f"teachers/{photo}"
        profile.save()
        print(f"Assigned {photo} to {profile.user.first_name} {profile.user.last_name}")

if __name__ == '__main__':
    assign_photos()
