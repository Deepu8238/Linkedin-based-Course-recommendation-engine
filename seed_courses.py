import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'course_recommender.settings')
django.setup()

from courses.models import Course, CoursePlatform

platform, _ = CoursePlatform.objects.get_or_create(name='SkillUp Original', website='http://localhost:8000')

dummy_courses = [
    {
        'title': 'Advanced Python Architectures',
        'description': 'Master Python system design patterns and build scalable backends.',
        'url': 'http://example.com/c1',
        'category': 'Trending in Tech',
        'thumbnail': 'https://images.unsplash.com/photo-1542831371-29b0f74f9713?w=500&q=80',
        'difficulty': 'advanced'
    },
    {
        'title': 'Complete Data Science Bootcamp',
        'description': 'Learn ML, Pandas, and Neural Networks from scratch.',
        'url': 'http://example.com/c2',
        'category': 'Trending in Tech',
        'thumbnail': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=500&q=80',
        'difficulty': 'intermediate'
    },
    {
        'title': 'React 18 for Beginners',
        'description': 'Modern web development with React hooks and context.',
        'url': 'http://example.com/c3',
        'category': 'Frontend Development',
        'thumbnail': 'https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=500&q=80',
        'difficulty': 'beginner'
    },
    {
        'title': 'Vue.js Masterclass',
        'description': 'Build reactive interfaces efficiently.',
        'url': 'http://example.com/v1',
        'category': 'Frontend Development',
        'thumbnail': 'https://images.unsplash.com/photo-1507721999472-8ed4421c4af2?w=500&q=80',
        'difficulty': 'intermediate'
    },
    {
        'title': 'Kubernetes & Docker Mastery',
        'description': 'Containerize and orchestrate your applications in the cloud.',
        'url': 'http://example.com/c4',
        'category': 'DevOps & Cloud',
        'thumbnail': 'https://images.unsplash.com/photo-1605745341112-85968b19335b?w=500&q=80',
        'difficulty': 'advanced'
    },
    {
        'title': 'AWS Certified Solutions Architect',
        'description': 'Pass the AWS exam and learn cloud infrastructure.',
        'url': 'http://example.com/a1',
        'category': 'DevOps & Cloud',
        'thumbnail': 'https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=500&q=80',
        'difficulty': 'intermediate'
    },
    {
        'title': 'UI/UX Design Masterclass',
        'description': 'Figma, prototyping, and professional user flows.',
        'url': 'http://example.com/c5',
        'category': 'Design & Product',
        'thumbnail': 'https://images.unsplash.com/photo-1561070791-2526d30994b5?w=500&q=80',
        'difficulty': 'intermediate'
    },
    {
        'title': 'Generative AI Applications',
        'description': 'Build the next generation of apps using Large Language Models.',
        'url': 'http://example.com/c6',
        'category': 'Trending in Tech',
        'thumbnail': 'https://images.unsplash.com/photo-1677442136019-21780ecad995?w=500&q=80',
        'difficulty': 'advanced'
    }
]

for d in dummy_courses:
    Course.objects.update_or_create(url=d['url'], defaults={**d, 'platform': platform})

print("Successfully injected dummy courses!")
