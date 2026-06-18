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

print("Generating the Ultimate Authentic Course Library...")

authentic_courses = [
    # --- WEB DEVELOPMENT ---
    {
        "title": "React JS Tutorial for Beginners",
        "description": "Programming with Mosh's legendary React crash course. Master components, state, and props.",
        "url": "https://www.youtube.com/watch?v=Ke90Tje7VS0",
        "category": "Web Development",
        "skills": "React, JavaScript, Frontend, UI",
        "difficulty": "Beginner",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/Ke90Tje7VS0/maxresdefault.jpg"
    },
    {
        "title": "Next.js 14 Full Course 2024",
        "description": "Build and deploy a full stack Next.js application by JavaScript Mastery.",
        "url": "https://www.youtube.com/watch?v=wm5gMKuwSYk",
        "category": "Web Development",
        "skills": "Next.js, React, Tailwind, Full Stack",
        "difficulty": "Intermediate",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/wm5gMKuwSYk/maxresdefault.jpg"
    },
    {
        "title": "Tailwind CSS Full Course",
        "description": "Rapidly build modern websites without leaving your HTML.",
        "url": "https://www.youtube.com/watch?v=ft30zcMlFao",
        "category": "Web Development",
        "skills": "CSS, Tailwind, Frontend Design",
        "difficulty": "Beginner",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/ft30zcMlFao/maxresdefault.jpg"
    },
    {
        "title": "Vue.js 3 Tutorial",
        "description": "Complete beginner to advanced guide to Vue by Net Ninja.",
        "url": "https://www.youtube.com/watch?v=YrxBCBibZo0",
        "category": "Web Development",
        "skills": "Vue.js, JavaScript, Frontend",
        "difficulty": "Beginner",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/YrxBCBibZo0/maxresdefault.jpg"
    },
    {
        "title": "HTML & CSS Full Course",
        "description": "12-hour comprehensive web design boot camp by freeCodeCamp.",
        "url": "https://www.youtube.com/watch?v=mU6anWqZJcc",
        "category": "Web Development",
        "skills": "HTML, CSS, Web Design",
        "difficulty": "Beginner",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/mU6anWqZJcc/maxresdefault.jpg"
    },
    
    # --- BACKEND DEVELOPMENT ---
    {
        "title": "Node.js and Express.js - Full Course",
        "description": "Master building REST APIs and heavily scalable backends by freeCodeCamp.",
        "url": "https://www.youtube.com/watch?v=Oe421EPjeBE",
        "category": "Backend Development",
        "skills": "Node.js, Express, Backend, API",
        "difficulty": "Intermediate",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/Oe421EPjeBE/maxresdefault.jpg"
    },
    {
        "title": "Python Django Tutorial",
        "description": "Build incredibly fast, secure backends using Python Django by Programming with Mosh.",
        "url": "https://www.youtube.com/watch?v=rHux0gMZ3Eg",
        "category": "Backend Development",
        "skills": "Python, Django, SQL",
        "difficulty": "Intermediate",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/rHux0gMZ3Eg/maxresdefault.jpg"
    },
    {
        "title": "Go Programming Tutorial",
        "description": "Learn Golang, the most powerful systems-level backend language, by freeCodeCamp.",
        "url": "https://www.youtube.com/watch?v=YS4e4q9oBaU",
        "category": "Backend Development",
        "skills": "Go, Golang, Microservices, Backend",
        "difficulty": "Advanced",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/YS4e4q9oBaU/maxresdefault.jpg"
    },
    {
        "title": "Spring Boot Tutorial for Beginners",
        "description": "Master Java Enterprise backend development using Spring Boot by Amigoscode.",
        "url": "https://www.youtube.com/watch?v=9SGDpanrc8U",
        "category": "Backend Development",
        "skills": "Java, Spring Boot, Enterprise Backend",
        "difficulty": "Intermediate",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/9SGDpanrc8U/maxresdefault.jpg"
    },
    {
        "title": "GraphQL Tutorial",
        "description": "Replace massive REST architectures with GraphQL by freeCodeCamp.",
        "url": "https://www.youtube.com/watch?v=ed8SzALpx1Q",
        "category": "Backend Development",
        "skills": "GraphQL, APIs, Backend",
        "difficulty": "Intermediate",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/ed8SzALpx1Q/maxresdefault.jpg"
    },

    # --- MACHINE LEARNING & DATA SCIENCE ---
    {
        "title": "Python for Beginners - Full Course",
        "description": "Programming with Mosh's 1-hour ultimate Python crash course.",
        "url": "https://www.youtube.com/watch?v=_uQrJ0TkZlc",
        "category": "Machine Learning",
        "skills": "Python, Scripting",
        "difficulty": "Beginner",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/_uQrJ0TkZlc/maxresdefault.jpg"
    },
    {
        "title": "Machine Learning for Everybody",
        "description": "Kylie Ying's massive FreeCodeCamp tutorial on decision trees, KNN, and Bayes.",
        "url": "https://www.youtube.com/watch?v=i_LwzRVP7bg",
        "category": "Machine Learning",
        "skills": "Machine Learning, Scikit-Learn, AI",
        "difficulty": "Intermediate",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/i_LwzRVP7bg/maxresdefault.jpg"
    },
    {
        "title": "PyTorch for Deep Learning",
        "description": "Zero to Mastery massive guide on Tensors, Neural Networks, and Image Classification.",
        "url": "https://www.youtube.com/watch?v=V_xro1bcAuA",
        "category": "Machine Learning",
        "skills": "PyTorch, Deep Learning, Neural Networks",
        "difficulty": "Advanced",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/V_xro1bcAuA/maxresdefault.jpg"
    },
    {
        "title": "SQL Tutorial - Full Database Course",
        "description": "Master Relational Databases. Everything you need for Data Science by freeCodeCamp.",
        "url": "https://www.youtube.com/watch?v=HXV3zeQKqGY",
        "category": "Machine Learning",
        "skills": "SQL, Databases, Postgres",
        "difficulty": "Beginner",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/HXV3zeQKqGY/maxresdefault.jpg"
    },

    # --- SYSTEM DESIGN & C.S. ---
    {
        "title": "System Design Interview Prep",
        "description": "ByteByteGo's masterclass on scaling backends to millions of users.",
        "url": "https://www.youtube.com/watch?v=i53Gi_Y3gco",
        "category": "System Design",
        "skills": "System Design, Architecture, Scalability",
        "difficulty": "Advanced",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/i53Gi_Y3gco/maxresdefault.jpg"
    },
    {
        "title": "Microservices Architecture Explained",
        "description": "Hussein Nasser explains monoliths vs microservices.",
        "url": "https://www.youtube.com/watch?v=1xo-0gCVhCU",
        "category": "System Design",
        "skills": "Microservices, Backend Architecture",
        "difficulty": "Intermediate",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/1xo-0gCVhCU/maxresdefault.jpg"
    },
    {
        "title": "Data Structures Easy to Advanced",
        "description": "William Fiset's comprehensive guide to Trees, Graphs, and Heaps.",
        "url": "https://www.youtube.com/watch?v=RBSGKlAvoiM",
        "category": "System Design",
        "skills": "Data Structures, Algorithms",
        "difficulty": "Intermediate",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/RBSGKlAvoiM/maxresdefault.jpg"
    },

    # --- CLOUD & DEVOPS ---
    {
        "title": "Docker Crash Course for Absolute Beginners",
        "description": "TechWorld with Nana's flawless guide to containerizing any application.",
        "url": "https://www.youtube.com/watch?v=pg19Z8LL06w",
        "category": "Cloud Computing",
        "skills": "Docker, Containers, DevOps",
        "difficulty": "Beginner",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/pg19Z8LL06w/maxresdefault.jpg"
    },
    {
        "title": "AWS Certified Cloud Practitioner",
        "description": "Pass your AWS certification smoothly with this enormous guide by freeCodeCamp.",
        "url": "https://www.youtube.com/watch?v=ZEIdGpNFWnk",
        "category": "Cloud Computing",
        "skills": "AWS, Cloud, Certification",
        "difficulty": "Beginner",
        "platform": fcc,
        "thumbnail": "https://img.youtube.com/vi/ZEIdGpNFWnk/maxresdefault.jpg"
    },
    {
        "title": "Kubernetes Tutorial for Beginners",
        "description": "Learn orchestration and highly available clusters by TechWorld with Nana.",
        "url": "https://www.youtube.com/watch?v=X48VuDVv0do",
        "category": "Cloud Computing",
        "skills": "Kubernetes, K8s, Orchestration, DevOps",
        "difficulty": "Advanced",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/X48VuDVv0do/maxresdefault.jpg"
    },
    {
        "title": "GitHub Actions CI/CD Crash Course",
        "description": "Automate all your testing and server deployments by Traversy Media.",
        "url": "https://www.youtube.com/watch?v=R8_veQiYBjI",
        "category": "Cloud Computing",
        "skills": "CI/CD, GitHub Actions, DevOps",
        "difficulty": "Intermediate",
        "platform": yt,
        "thumbnail": "https://img.youtube.com/vi/R8_veQiYBjI/maxresdefault.jpg"
    }
]

from profiles.models import Skill

count = 0
for cd in authentic_courses:
    if not Course.objects.filter(url=cd['url']).exists():
        skills_str = cd.pop('skills', '')
        course_obj = Course.objects.create(**cd)
        
        # Parse and attach M2M skills
        if skills_str:
            for skill_name in skills_str.split(','):
                skill_obj, _ = Skill.objects.get_or_create(name=skill_name.strip())
                course_obj.skills.add(skill_obj)
                
        count += 1

print(f"Successfully injected {count} authentic, 100% real tech courses into the Database!")
