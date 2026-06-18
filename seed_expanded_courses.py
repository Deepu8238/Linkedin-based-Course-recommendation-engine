import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'course_recommender.settings')
django.setup()

from courses.models import Course, CoursePlatform

# Re-fetch default platforms securely
fcc = CoursePlatform.objects.filter(name__icontains="freeCodeCamp").first()
if not fcc:
    fcc = CoursePlatform.objects.create(name="freeCodeCamp", website="https://freecodecamp.org")

yt = CoursePlatform.objects.filter(name__icontains="YouTube").first()
if not yt:
    yt = CoursePlatform.objects.create(name="YouTube", website="https://youtube.com")

print("Generating expanded course library...")

extended_courses = [
    # Top Picks / Web Dev Expansion
    {"title": "Advanced React Patterns", "description": "Master React hooks and context.", "url": "#", "category": "Web Development", "difficulty": "Advanced", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=600&h=338&fit=crop"},
    {"title": "Next.js 14 Full Course", "description": "App router, Server Actions, and Auth.", "url": "#", "category": "Web Development", "difficulty": "Intermediate", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=600&h=338&fit=crop"},
    {"title": "CSS Grid & Flexbox Masterclass", "description": "Build responsive layouts from scratch.", "url": "#", "category": "Web Development", "difficulty": "Beginner", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1507721999472-8ed4421b4af2?w=600&h=338&fit=crop"},
    {"title": "Vue.js 3 from Scratch", "description": "Complete guide to the Vue ecosystem.", "url": "#", "category": "Web Development", "difficulty": "Beginner", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=600&h=338&fit=crop"},
    {"title": "Tailwind CSS Tutorial", "description": "Rapid UI building with Tailwind.", "url": "#", "category": "Web Development", "difficulty": "Beginner", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1509356843151-3e7d96241e11?w=600&h=338&fit=crop"},

    # Backend Expansion
    {"title": "Node.js Microservices", "description": "Build scalable backend architectures.", "url": "#", "category": "Backend Development", "difficulty": "Advanced", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=600&h=338&fit=crop"},
    {"title": "Go Programming for Backend", "description": "Learn Golang for high performance.", "url": "#", "category": "Backend Development", "difficulty": "Intermediate", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=600&h=338&fit=crop"},
    {"title": "Spring Boot Java Masterclass", "description": "Enterprise API development.", "url": "#", "category": "Backend Development", "difficulty": "Intermediate", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=600&h=338&fit=crop"},
    {"title": "GraphQL APIs with Apollo", "description": "Modern API querying.", "url": "#", "category": "Backend Development", "difficulty": "Intermediate", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&h=338&fit=crop"},

    # Machine Learning Expansion
    {"title": "Deep Learning with PyTorch", "description": "Neural networks from scratch.", "url": "#", "category": "Machine Learning", "difficulty": "Advanced", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1620712943543-bcc4688e7485?w=600&h=338&fit=crop"},
    {"title": "NLP & Transformers", "description": "Build language models.", "url": "#", "category": "Machine Learning", "difficulty": "Advanced", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=600&h=338&fit=crop"},
    {"title": "Computer Vision Crash Course", "description": "OpenCV and image processing.", "url": "#", "category": "Machine Learning", "difficulty": "Intermediate", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=600&h=338&fit=crop"},
    {"title": "Data Engineering Path", "description": "ETL pipelines and Big Data.", "url": "#", "category": "Machine Learning", "difficulty": "Intermediate", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&h=338&fit=crop"},

    # Cloud & DevOps (New Category)
    {"title": "AWS Certified Solutions Architect", "description": "Pass your AWS exam.", "url": "#", "category": "Cloud Computing", "difficulty": "Intermediate", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=600&h=338&fit=crop"},
    {"title": "Docker & Kubernetes Basics", "description": "Container orchestration fundamentals.", "url": "#", "category": "Cloud Computing", "difficulty": "Beginner", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1618401471353-b98afee0b2eb?w=600&h=338&fit=crop"},
    {"title": "CI/CD Pipelines with GitHub Actions", "description": "Automate deployments seamlessly.", "url": "#", "category": "Cloud Computing", "difficulty": "Intermediate", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1563986768609-322da13575f3?w=600&h=338&fit=crop"},
    
    # System Design (New Category)
    {"title": "Grokking System Design", "description": "Crack your FAANG interview.", "url": "#", "category": "System Design", "difficulty": "Advanced", "platform": yt, "thumbnail": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=600&h=338&fit=crop"},
    {"title": "Microservices Architecture", "description": "Designing scalable systems.", "url": "#", "category": "System Design", "difficulty": "Advanced", "platform": fcc, "thumbnail": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=600&h=338&fit=crop"}
]

count = 0
for i, cd in enumerate(extended_courses):
    # Ensure URLs are perfectly unique to pass DB constraints
    cd['url'] = f"https://skillup.com/course/placeholder-{i}"
    # Skip if exists
    if not Course.objects.filter(title=cd['title']).exists():
        Course.objects.create(**cd)
        count += 1

print(f"Successfully injected {count} high-quality placeholder courses into the Database!")
