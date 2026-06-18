import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'course_recommender.settings')
django.setup()

from courses.models import TechCreator

creators = [
    {
        'name': 'CodeWithHarry',
        'bio': 'One of the largest Indian coding channels. Creating high quality programming content in Hindi.',
        'subscriber_count': '6.2M Subscribers',
        'topics': 'Python, Web Development, Java, C++, React',
        'channel_url': 'https://www.youtube.com/@CodeWithHarry',
        'avatar_url': 'https://ui-avatars.com/api/?name=Code+With+Harry&background=E50914&color=fff&size=200'
    },
    {
        'name': 'Harkirat Singh',
        'bio': 'Full stack developer, open source contributor, teaching Web3, DevOps, and advanced MERN.',
        'subscriber_count': '500K Subscribers',
        'topics': 'Web Development, DevOps, Docker, Next.js, System Design',
        'channel_url': 'https://www.youtube.com/@harkirat1',
        'avatar_url': 'https://ui-avatars.com/api/?name=Harkirat+Singh&background=141414&color=E50914&size=200'
    },
    {
        'name': 'Take U Forward (Striver)',
        'bio': 'Master Data Structures and Algorithms for top tech company placements.',
        'subscriber_count': '1.2M Subscribers',
        'topics': 'Data Structures, Algorithms, System Design, Java, C++',
        'channel_url': 'https://www.youtube.com/@takeUforward',
        'avatar_url': 'https://ui-avatars.com/api/?name=Striver&background=46d369&color=fff&size=200'
    },
    {
        'name': 'NeetCode',
        'bio': 'Ex-Google SWE breaking down LeetCode patterns and algorithm solutions.',
        'subscriber_count': '1M Subscribers',
        'topics': 'Python, Algorithms, Data Structures, System Design',
        'channel_url': 'https://www.youtube.com/@NeetCode',
        'avatar_url': 'https://ui-avatars.com/api/?name=NeetCode&background=f40612&color=fff&size=200'
    },
    {
        'name': 'Fireship',
        'bio': 'High-intensity code tutorials to help you build and ship apps faster.',
        'subscriber_count': '3.5M Subscribers',
        'topics': 'Web Development, JavaScript, Next.js, Cloud Computing, Frontend',
        'channel_url': 'https://www.youtube.com/@Fireship',
        'avatar_url': 'https://ui-avatars.com/api/?name=Fireship&background=222&color=fff&size=200'
    },
    {
        'name': 'TechLead',
        'bio': 'Ex-Google/Ex-Facebook tech lead discussing SWE life, tech trends, and career advice.',
        'subscriber_count': '1.5M Subscribers',
        'topics': 'Leadership, Software Engineering, Productivity',
        'channel_url': 'https://www.youtube.com/@TechLead',
        'avatar_url': 'https://ui-avatars.com/api/?name=Tech+Lead&background=737373&color=fff&size=200'
    }
]

TechCreator.objects.all().delete()
for creator in creators:
    TechCreator.objects.create(**creator)

print(f"Successfully seeded {len(creators)} top Tech Creators!")
