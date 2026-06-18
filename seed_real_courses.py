import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'course_recommender.settings')
django.setup()

from courses.models import Course, CoursePlatform

# We define two major platforms for the real data
fcc_platform, _ = CoursePlatform.objects.get_or_create(
    name='freeCodeCamp', 
    defaults={
        'website': 'https://www.freecodecamp.org/',
        'logo': 'https://design-style-guide.freecodecamp.org/downloads/fcc_primary_large.jpg'
    }
)

youtube_platform, _ = CoursePlatform.objects.get_or_create(
    name='YouTube',
    defaults={
        'website': 'https://youtube.com',
        'logo': 'https://upload.wikimedia.org/wikipedia/commons/b/b8/YouTube_Logo_2017.svg'
    }
)

# A curated list of incredibly popular, real full-length courses currently on YouTube
real_courses = [
    {
        'title': 'Harvard CS50 - Full Computer Science University Course',
        'description': 'An introduction to the intellectual enterprises of computer science and the art of programming.',
        'url': 'https://www.youtube.com/watch?v=8mAITcNt710',
        'category': 'Trending in Tech',
        'thumbnail': 'https://img.youtube.com/vi/8mAITcNt710/maxresdefault.jpg',
        'difficulty': 'beginner',
        'platform': fcc_platform,
        'rating': 4.9
    },
    {
        'title': 'Python for Beginners - Full Course',
        'description': 'Learn Python programming from scratch. This course teaches basic to advanced Python concepts.',
        'url': 'https://www.youtube.com/watch?v=rfscVS0vtbw',
        'category': 'Backend Development',
        'thumbnail': 'https://img.youtube.com/vi/rfscVS0vtbw/maxresdefault.jpg',
        'difficulty': 'beginner',
        'platform': fcc_platform,
        'rating': 4.8
    },
    {
        'title': 'React Course - Beginner\'s Tutorial for React JavaScript Library [2022]',
        'description': 'React from scratch. Build robust frontend web applications using React hooks.',
        'url': 'https://www.youtube.com/watch?v=bMknfKXIFA8',
        'category': 'Frontend Development',
        'thumbnail': 'https://img.youtube.com/vi/bMknfKXIFA8/maxresdefault.jpg',
        'difficulty': 'intermediate',
        'platform': fcc_platform,
        'rating': 4.9
    },
    {
        'title': 'Docker for Beginners: Full Course',
        'description': 'Learn Docker step-by-step. Understand containers, images, and networking.',
        'url': 'https://www.youtube.com/watch?v=fqMOX6JJhGo',
        'category': 'DevOps & Cloud',
        'thumbnail': 'https://img.youtube.com/vi/fqMOX6JJhGo/maxresdefault.jpg',
        'difficulty': 'intermediate',
        'platform': fcc_platform,
        'rating': 4.7
    },
    {
        'title': 'System Design Course for Beginners',
        'description': 'Master System Design patterns for interviews and real-world microservices architecture.',
        'url': 'https://www.youtube.com/watch?v=m8Icp_Cid5o',
        'category': 'Trending in Tech',
        'thumbnail': 'https://img.youtube.com/vi/m8Icp_Cid5o/maxresdefault.jpg',
        'difficulty': 'advanced',
        'platform': fcc_platform,
        'rating': 4.9
    },
    {
        'title': 'Machine Learning for Everybody - Full Course',
        'description': 'Learn Machine Learning from scratch! Covers data manipulation, data viz, math, and model building.',
        'url': 'https://www.youtube.com/watch?v=i_LwzRmA_08',
        'category': 'Data & AI',
        'thumbnail': 'https://img.youtube.com/vi/i_LwzRmA_08/maxresdefault.jpg',
        'difficulty': 'intermediate',
        'platform': fcc_platform,
        'rating': 4.8
    },
    {
        'title': 'AWS Certified Cloud Practitioner Certification Course',
        'description': 'Pass the AWS CCP exam with this full 14-hour course covering all AWS services.',
        'url': 'https://www.youtube.com/watch?v=3hLmDS179YE',
        'category': 'DevOps & Cloud',
        'thumbnail': 'https://img.youtube.com/vi/3hLmDS179YE/maxresdefault.jpg',
        'difficulty': 'beginner',
        'platform': fcc_platform,
        'rating': 4.8
    },
    {
        'title': 'Next.js 14 Full Course 2024 | Build and Deploy a Full Stack App',
        'description': 'Master Next.js 14 App Router, Server Actions, Tailwind CSS, and MongoDB.',
        'url': 'https://www.youtube.com/watch?v=wm5gMKuwSYk',
        'category': 'Frontend Development',
        'thumbnail': 'https://img.youtube.com/vi/wm5gMKuwSYk/maxresdefault.jpg',
        'difficulty': 'advanced',
        'platform': youtube_platform,
        'rating': 4.9
    },
    {
        'title': 'Figma UI/UX Design Tutorial',
        'description': 'Learn how to design amazing user interfaces and experiences in Figma.',
        'url': 'https://www.youtube.com/watch?v=jwB_7n2_t1c',
        'category': 'Design & Product',
        'thumbnail': 'https://img.youtube.com/vi/jwB_7n2_t1c/maxresdefault.jpg',
        'difficulty': 'beginner',
        'platform': fcc_platform,
        'rating': 4.6
    },
    {
        'title': 'Generative AI Full Course – Gemini Pro, OpenAI, Llama, Langchain',
        'description': 'Learn to build GenAI applications using LangChain, OpenAI API, and open-source models.',
        'url': 'https://www.youtube.com/watch?v=mEsleV16qdo',
        'category': 'Data & AI',
        'thumbnail': 'https://img.youtube.com/vi/mEsleV16qdo/maxresdefault.jpg',
        'difficulty': 'advanced',
        'platform': youtube_platform,
        'rating': 4.9
    },
    {
        'title': 'Learn Go Programming - Golang Tutorial for Beginners',
        'description': 'Go is one of the fastest growing programming languages. Learn it here!',
        'url': 'https://www.youtube.com/watch?v=YS4e4q9oBaU',
        'category': 'Backend Development',
        'thumbnail': 'https://img.youtube.com/vi/YS4e4q9oBaU/maxresdefault.jpg',
        'difficulty': 'intermediate',
        'platform': fcc_platform,
        'rating': 4.7
    },
    {
        'title': 'PostgreSQL Tutorial for Beginners',
        'description': 'Learn PostgreSQL basics. SQL queries, joins, foreign keys and database management.',
        'url': 'https://www.youtube.com/watch?v=qw--VYLpxG4',
        'category': 'Backend Development',
        'thumbnail': 'https://img.youtube.com/vi/qw--VYLpxG4/maxresdefault.jpg',
        'difficulty': 'beginner',
        'platform': fcc_platform,
        'rating': 4.8
    }
]

# Wipe existing dummy courses safely using Django ORM
Course.objects.all().delete()
print("Cleared old dummy courses.")

# Insert real courses
for c in real_courses:
    Course.objects.create(**c)

print(f"Successfully seeded {len(real_courses)} real courses from FreeCodeCamp and YouTube!")
