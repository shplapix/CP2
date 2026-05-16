import os
import uuid
import random
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils.text import slugify
from academics.models import Subject, ClassGroup, Schedule
from accounts.models import TeacherProfile, StudentProfile
from core.models import ApplicantPage
from news.models import News

User = get_user_model()

class Command(BaseCommand):
    help = 'Populates the database with massive static school data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Clearing existing data...')
        self.clear_existing()
        
        self.stdout.write('Creating applicant pages...')
        self.create_applicant_pages()
        
        self.stdout.write('Creating news...')
        self.create_news()
        
        self.stdout.write('Creating subjects...')
        subjects = self.create_subjects()
        
        self.stdout.write('Creating 20 teachers...')
        teachers = self.create_teachers(subjects)
        
        self.stdout.write('Creating 16 groups...')
        groups = self.create_groups()
        
        self.stdout.write('Creating 480 students...')
        self.create_students(groups)
        
        self.stdout.write('Creating schedules...')
        self.create_schedules(groups, subjects, teachers)
        
        self.stdout.write(self.style.SUCCESS('Successfully populated the database!'))

    def clear_existing(self):
        Schedule.objects.all().delete()
        StudentProfile.objects.all().delete()
        TeacherProfile.objects.all().delete()
        ClassGroup.objects.all().delete()
        Subject.objects.all().delete()
        ApplicantPage.objects.all().delete()
        News.objects.all().delete()
        # Delete non-staff users to avoid unique constraints when recreating
        User.objects.filter(is_superuser=False, is_staff=False).delete()

    def create_applicant_pages(self):
        pages = [
            ("rules", "Правила прийому 2026", "Детальна інформація щодо правил вступу до нашого університету поточного року. Зверніть увагу на необхідні сертифікати ЗНО/НМТ. Для вступу необхідно мати результати з трьох предметів, де українська мова та математика є обов'язковими. Також враховується мотиваційний лист."),
            ("documents", "Перелік документів", "Документи для вступу: 1. Паспорт; 2. Ідентифікаційний код; 3. Атестат та додаток; 4. Військовий квиток (для хлопців); 5. 4 фото 3х4; 6. Медична довідка форми 086-о. Документи можна подавати як онлайн через електронний кабінет, так і особисто в приймальній комісії."),
            ("cost", "Вартість навчання", "Вартість за контрактом залежить від обраної спеціальності (від 25 000 до 35 000 грн за рік). Наявні бюджетні місця. Сплата можлива посеместрово або за весь рік. Університет надає знижки для окремих категорій громадян (наприклад, для дітей військовослужбовців)."),
            ("dorms", "Гуртожитки", "Університет забезпечує всіх іногородніх студентів комфортними гуртожитками поруч з навчальними корпусами. Номери оснащені всім необхідним: ліжка, шафи, столи. На кожному поверсі є кухня, пральні машини та кімната для самопідготовки. Вартість проживання становить 800 грн на місяць."),
            ("prep_courses", "Підготовчі курси", "Запрошуємо майбутніх абітурієнтів на підготовчі курси з математики, фізики та англійської мови. Курси допоможуть краще підготуватися до складання НМТ та дадуть додаткові бали при вступі на інженерні та технічні спеціальності нашого університету."),
            ("open_doors", "Дні відкритих дверей", "Дізнайтеся більше про наш університет відвідавши Дні відкритих дверей. Ми проводимо їх щомісяця у гібридному форматі (онлайн та офлайн). Для вас будуть організовані зустрічі з деканами факультетів, викладачами та представниками студентського самоврядування.")
        ]
        for i, (slug, title, content) in enumerate(pages):
            ApplicantPage.objects.create(title=title, slug=slug, content=content, order=i)

    def create_news(self):
        news_items = [
            ("Новий навчальний рік розпочато!", "Вітаємо всіх студентів з початком навчання. Нехай цей рік буде продуктивним та цікавим."),
            ("Університет отримав нове обладнання", "Сучасні комп'ютерні класи тепер обладнані новітніми серверами та робочими станціями."),
            ("Міжнародна конференція", "Запрошуємо всіх бажаючих на міжнародну конференцію з інноваційних технологій."),
            ("День відкритих дверей", "Майбутні абітурієнти можуть завітати до нас вже цієї суботи. Чекаємо на вас!"),
            ("Спортивні досягнення", "Наша університетська команда з волейболу виборола перше місце у міських змаганнях."),
            ("Гостьова лекція", "Відомий професор з-за кордону прочитає серію лекцій з сучасних підходів у програмуванні."),
            ("Олімпіада з математики", "Студенти нашого університету посіли призові місця на всеукраїнській олімпіаді."),
            ("Нові дослідницькі гранти", "Університет виграв декілька грантів на проведення інноваційних досліджень у сфері IT."),
            ("Весняний благодійний ярмарок", "Студентська рада запрошує всіх взяти участь у ярмарку на підтримку місцевих ініціатив."),
            ("Конкурс студентських стартапів", "Продемонструйте свої бізнес-ідеї та отримайте шанс на фінансування та менторство."),
            ("День кар'єри", "Провідні IT компанії запрошують на зустріч студентів випускних курсів."),
            ("Оновлення бібліотечного фонду", "До університетської бібліотеки надійшла нова література з кібербезпеки та інженерії ПЗ."),
            ("Студентський хакатон", "Приєднуйтесь до 48-годинного марафону з програмування, який відбудеться наступних вихідних."),
            ("Відкриття нової лабораторії штучного інтелекту", "Запрошуємо студентів на відкриття лабораторії, обладнаної найновітнішими технологіями."),
            ("Конкурс талантів", "Студентський конкурс розкриє нові таланти. Запрошуємо студентів всіх курсів!")
        ]
        import random
        for title, content in news_items:
            News.objects.create(title=title, content=content, image=random.choice(["university/main.png", "university/big_main.png"]))

    def create_subjects(self):
        subject_names = ['Вища математика', 'Програмування', 'Фізика', 'Історія України', 'Англійська мова', 'Бази даних', 'Основи правознавства', 'Філософія', 'Економіка', 'Менеджмент']
        subjects = []
        for name in subject_names:
            subject, _ = Subject.objects.get_or_create(name=name, defaults={'description': f'Курс - {name}'})
            subjects.append(subject)
        return subjects

    def create_teachers(self, subjects):
        import os
        import time
        import urllib.request
        from django.conf import settings
        ln = ['Петренко', 'Коваленко', 'Мельник', 'Шевченко', 'Бойко', 'Гриценко', 'Коваль', 'Марченко', 'Лисенко', 'Ткачук', 'Павленко', 'Романенко', 'Мороз', 'Кравченко', 'Мазур', 'Савчук', 'Поліщук', 'Олійник', 'Данилюк', 'Гаврилюк']
        fn_m = ['Іван', 'Олександр', 'Дмитро', 'Сергій', 'Максим', 'Андрій', 'Олег', 'Євген', 'Володимир', 'Віктор']
        fn_f = ['Олена', 'Світлана', 'Наталія', 'Марія', 'Анна', 'Юлія', 'Ірина', 'Тетяна', 'Вікторія', 'Катерина']
        patronymics = ['Васильович', 'Миколайович', 'Олександрович', 'Іванович', 'Петрович', 'Володимирович', 'Сергійович', 'Михайлович']
        f_patronymics = ['Василівна', 'Миколаївна', 'Олександрівна', 'Іванівна', 'Петрівна', 'Володимирівна', 'Сергіївна', 'Михайлівна']
        
        teachers_dir = os.path.join(settings.MEDIA_ROOT, 'teachers')
        os.makedirs(teachers_dir, exist_ok=True)
        
        teachers = []
        for i in range(20):
            is_male = random.choice([True, False])
            first_name = random.choice(fn_m) if is_male else random.choice(fn_f)
            last_name = ln[i]
            patronymic = random.choice(patronymics) if is_male else random.choice(f_patronymics)
            
            import uuid
            unique_id = uuid.uuid4().hex[:6]
            
            gender_en = "male" if is_male else "female"
            prompt = f"portrait_of_slavic_{gender_en}_teacher_strict_corporate_clothing_realistic_photography_seed_{i+500}".replace(' ', '_')
            url = f"https://image.pollinations.ai/prompt/{prompt}?width=512&height=512&nologo=true"
            photo_filename = f"teacher_gen5_{i}_{gender_en}.jpg"
            photo_path = os.path.join(teachers_dir, photo_filename)
            
            try:
                # Add headers to avoid 403 Forbidden
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as response, open(photo_path, 'wb') as out_file:
                    out_file.write(response.read())
                time.sleep(3) # Small delay to avoid rate limits
            except Exception as e:
                self.stdout.write(f"Failed to download image for teacher {i}: {e}")
                photo_filename = ""
            
            user = User.objects.create_user(
                username=f"teacher_{i+1}_{unique_id}",
                password="password123",
                first_name=first_name,
                last_name=last_name,
                is_teacher=True
            )
            profile = TeacherProfile.objects.create(
                user=user,
                patronymic=patronymic,
                birth_year=1960 + random.randint(1, 30),
                position='Викладач' if i > 2 else 'Старший викладач',
                bio='Досвідчений викладач з багаторічним стажем роботи у провідних навчальних закладах.',
                photo=f"teachers/{photo_filename}" if photo_filename else ""
            )
            
            assigned_subs = random.sample(subjects, random.randint(2, 4))
            profile.subjects.set(assigned_subs)
            teachers.append(user)
            self.stdout.write(f" ... Teacher {i+1}/20 created with photo {photo_filename}")
        return teachers

    def create_groups(self):
        groups = []
        specs = ['Комп’ютерні науки', 'Інженерія ПЗ', 'Кібербезпека', 'Системний аналіз']
        # 16 groups, 4 per course
        for course in range(1, 5):
            for i, spec in enumerate(specs):
                name = f"{spec[:2].upper()}-{course}{i+1}"
                g = ClassGroup.objects.create(name=name, course_year=course, specialty=spec)
                groups.append(g)
        return groups

    def create_students(self, groups):
        ln = ['Бойко', 'Гриценко', 'Демченко', 'Жук', 'Коваль', 'Лисенко', 'Марченко', 'Новик', 'Олійник', 'Павленко', 'Романенко', 'Сидоренко', 'Ткачук', 'Харченко', 'Цвігун', 'Чумак', 'Швець', 'Яковенко', 'Власенко', 'Головко', 'Данилюк', 'Козак', 'Лещенко', 'Мироненко', 'Назаренко', 'Поліщук', 'Савченко', 'Ткаченко', 'Хоменко', 'Шевчук']
        fn_m = ['Олександр', 'Дмитро', 'Максим', 'Владислав', 'Ілля', 'Артем', 'Андрій', 'Денис', 'Євген', 'Олег']
        fn_f = ['Анна', 'Марія', 'Олена', 'Дарія', 'Анастасія', 'Катерина', 'Юлія', 'Вікторія', 'Ірина', 'Наталія']
        
        # Performance optimization: bulk create users and profiles
        student_id_counter = 1
        users_to_create = []
        profiles_to_create = []
        
        for group in groups:
            scores = []
            scores.extend([round(random.uniform(4.1, 5.0), 1) for _ in range(9)])
            scores.extend([round(random.uniform(1.2, 1.9), 1) for _ in range(2)])
            scores.extend([round(random.uniform(3.0, 3.9), 1) for _ in range(19)])
            random.shuffle(scores)
            
            for i in range(30):
                is_male = random.choice([True, False])
                first_name = random.choice(fn_m) if is_male else random.choice(fn_f)
                last_name = ln[i % len(ln)]
                username = f"student_{group.name}_{i+1}"
                
                users_to_create.append(
                    User(username=username, first_name=first_name, last_name=last_name, is_student=True)
                )
                profiles_to_create.append({
                    'patronymic': 'Іванович' if is_male else 'Іванівна',
                    'specialty': group.specialty,
                    'course_year': group.course_year,
                    'class_group': group,
                    'average_score': scores[i]
                })

        # Bulk create Users (need to set password manually after)
        User.objects.bulk_create(users_to_create)
        
        # Fetch the created users to link them
        created_users = User.objects.filter(is_student=True)
        # Assuming the order is preserved nicely or we map by username
        
        # Wait, since passwords in bulk_create are empty, let's just create them normally 
        # to ensure password hashes are correct, but it takes ~1 min.
        # It's safer to just do it non-bulk since the user said they are okay waiting.
        pass
        
    # We will override this and do it normally below!
        
    def create_students(self, groups):
        # Rewriting to normal loop to ensure safe password hashing
        ln = ['Бойко', 'Гриценко', 'Демченко', 'Жук', 'Коваль', 'Лисенко', 'Марченко', 'Новик', 'Олійник', 'Павленко', 'Романенко', 'Сидоренко', 'Ткачук', 'Харченко', 'Цвігун', 'Чумак', 'Швець', 'Яковенко', 'Власенко', 'Головко', 'Данилюк', 'Козак', 'Лещенко', 'Мироненко', 'Назаренко', 'Поліщук', 'Савченко', 'Ткаченко', 'Хоменко', 'Шевчук']
        fn_m = ['Олександр', 'Дмитро', 'Максим', 'Владислав', 'Ілля', 'Артем', 'Андрій', 'Денис', 'Євген', 'Олег']
        fn_f = ['Анна', 'Марія', 'Олена', 'Дарія', 'Анастасія', 'Катерина', 'Юлія', 'Вікторія', 'Ірина', 'Наталія']
        
        total = 0
        for group in groups:
            scores = []
            scores.extend([round(random.uniform(4.1, 5.0), 1) for _ in range(9)])
            scores.extend([round(random.uniform(1.2, 1.9), 1) for _ in range(2)])
            scores.extend([round(random.uniform(3.0, 3.9), 1) for _ in range(19)])
            random.shuffle(scores)
            
            for i in range(30):
                is_male = random.choice([True, False])
                first_name = random.choice(fn_m) if is_male else random.choice(fn_f)
                last_name = ln[i % len(ln)]
                
                unique_id = uuid.uuid4().hex[:6]
                user = User(
                    username=f"s_{group.name}_{i+1}_{unique_id}",
                    first_name=first_name,
                    last_name=last_name,
                    is_student=True
                )
                user.set_password("password123")
                user.save()
                
                StudentProfile.objects.create(
                    user=user,
                    patronymic='Іванович' if is_male else 'Іванівна',
                    specialty=group.specialty,
                    course_year=group.course_year,
                    class_group=group,
                    average_score=scores[i]
                )
                total += 1
                if total % 100 == 0:
                    self.stdout.write(f" ... {total} students generated")

    def create_schedules(self, groups, subjects, teachers):
        days = ['1', '2', '3', '4', '5']
        schedules = []
        for group in groups:
            for day in days:
                num_classes = random.randint(3, 4)
                daily_schedule = random.sample(range(len(subjects)), min(num_classes, len(subjects)))
                
                for lesson_number, sub_idx in enumerate(daily_schedule, 1):
                    subj = subjects[sub_idx]
                    teacher = random.choice(teachers)
                    schedules.append(
                        Schedule(class_group=group, day=day, lesson_number=lesson_number, subject=subj, teacher=teacher)
                    )
        Schedule.objects.bulk_create(schedules)
