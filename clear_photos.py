import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_project.settings')
django.setup()

from accounts.models import TeacherProfile

def clear_photos():
    profiles = TeacherProfile.objects.all()
    count = 0
    for profile in profiles:
        if profile.photo:
            profile.photo.delete(save=False)
            profile.photo = None
            profile.save()
            count += 1
    print(f"Cleared {count} photos.")

if __name__ == '__main__':
    clear_photos()
