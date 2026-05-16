import os
import django
import time
import urllib.request
import uuid

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_project.settings")
django.setup()

from django.conf import settings
from accounts.models import TeacherProfile

def fix_photos():
    teachers = TeacherProfile.objects.all()
    teachers_dir = os.path.join(settings.MEDIA_ROOT, 'teachers')
    os.makedirs(teachers_dir, exist_ok=True)
    
    for count, profile in enumerate(teachers, 1):
        if profile.photo and 'teacher_gen5' in profile.photo.name and os.path.exists(profile.photo.path):
            print(f"Teacher {profile.user.first_name} {profile.user.last_name} already has a valid generated photo.")
            continue
            
        print(f"Generating photo for {profile.user.first_name} {profile.user.last_name}...")
        
        # Determine gender based on patronymic (since 'Іванівна', 'Миколаївна' end in 'на')
        is_female = profile.patronymic.endswith('на') or profile.patronymic.endswith('а')
        gender_en = "female" if is_female else "male"
        
        prompt = f"portrait_of_slavic_{gender_en}_teacher_strict_corporate_clothing_realistic_photography_photo_seed_{uuid.uuid4().hex[:5]}".replace(' ', '_')
        url = f"https://image.pollinations.ai/prompt/{prompt}?width=512&height=512&nologo=true"
        photo_filename = f"teacher_fixed_{uuid.uuid4().hex[:6]}_{gender_en}.jpg"
        photo_path = os.path.join(teachers_dir, photo_filename)
        
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response, open(photo_path, 'wb') as out_file:
                out_file.write(response.read())
            print(f"Success! Saved to {photo_filename}")
            profile.photo = f"teachers/{photo_filename}"
            profile.save()
            time.sleep(3) # Throttle to respect API limits
        except Exception as e:
            print(f"Failed to download image for {profile.user.first_name}: {e}")

if __name__ == '__main__':
    fix_photos()
