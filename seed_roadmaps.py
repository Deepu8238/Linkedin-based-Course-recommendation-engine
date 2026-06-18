import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'course_recommender.settings')
django.setup()

from courses.models import Roadmap, RoadmapStep

# Clear existing safely
Roadmap.objects.all().delete()

# Create the comprehensive Data Science Roadmap
ds_roadmap = Roadmap.objects.create(
    title="Data Science Zero to Hero",
    description="The ultimate, no-nonsense roadmap to becoming a Data Scientist. Goes from Python basics to advanced machine learning and business intelligence tools. Verified by top industry experts.",
    thumbnail_url="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800&q=80",
    match_tags="Data Science, Machine Learning, Python, Data Analysis, SQL",
    difficulty="Beginner to Advanced"
)

# Phase 1
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=1,
    title="Learn Python Basics (No coding experience? No problem!)",
    description="Automate the Boring Stuff with Python – Free book (perfect for beginners).",
    resource_name="Automate the Boring Stuff",
    resource_url="https://dokumen.pub/automate-the-boring-stuff-with-python-3rd-edition-early-access-3nbsped-9781718503403-9781718503410.html"
)
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=2,
    title="Learn Python Basics (Academic Foundation)",
    description="CS50 Introduction to Programming (Harvard - Free on edX) – Great foundation in coding.",
    resource_name="Harvard CS50 Python",
    resource_url="https://pll.harvard.edu/course/cs50s-introduction-programming-python"
)

# Phase 2
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=3,
    title="Data Analysis: Pandas",
    description="Essential for handling data. Pandas Micro-Course.",
    resource_name="Kaggle Pandas",
    resource_url="https://www.kaggle.com/learn/pandas"
)
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=4,
    title="Data Analysis: NumPy",
    description="Essential mathematical arrays for handling data.",
    resource_name="Kaggle NumPy",
    resource_url="https://www.kaggle.com/code/legendadnan/numpy-tutorial-for-beginners-data-science"
)
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=5,
    title="Visualization Libraries",
    description="Learn to visualize data for insights using Matplotlib & Seaborn.",
    resource_name="Matplotlib Guide",
    resource_url="https://www.kaggle.com/code/prashant111/matplotlib-tutorial-for-beginners"
)
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=6,
    title="Structured Certification",
    description="Google Data Analytics Certificate (Coursera) – Structured learning.",
    resource_name="Google Data Analytics",
    resource_url="https://www.coursera.org/professional-certificates/google-data-analytics"
)

# Phase 3
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=7,
    title="Learn SQL (Super important for Data Analysts)",
    description="SQLBolt (Free Interactive Lessons) – Great for beginners.",
    resource_name="SQLBolt",
    resource_url="https://sqlbolt.com/"
)
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=8,
    title="Advanced SQL",
    description="Mode Analytics SQL Tutorial – Real-world SQL queries & exercises.",
    resource_name="Mode Analytics",
    resource_url="https://mode.com/online-sql-editor"
)

# Phase 4
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=9,
    title="Work on Real-World Projects & Build a Portfolio",
    description="Kaggle (Free datasets + projects) – Best way to gain hands-on experience.",
    resource_name="Kaggle Datasets",
    resource_url="https://www.kaggle.com/datasets"
)
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=10,
    title="Guided Data Analysis Projects",
    description="Data Analysis with Python (freeCodeCamp course)",
    resource_name="freeCodeCamp Data Analysis",
    resource_url="https://www.freecodecamp.org/learn/data-analysis-with-python/"
)

# Phase 5
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=11,
    title="Learn Business Intelligence: Power BI",
    description="These tools make you stand out. Power BI (Microsoft Learn - Free).",
    resource_name="Power BI Course",
    resource_url="https://learn.microsoft.com/en-us/training/powerplatform/power-bi"
)
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=12,
    title="Learn Business Intelligence: Tableau",
    description="Visualizing data for stakeholders using Tableau (Free Public Version)",
    resource_name="Tableau Public",
    resource_url="https://public.tableau.com/app/discover"
)

# Additional
RoadmapStep.objects.create(
    roadmap=ds_roadmap, step_number=13,
    title="Structured Bootcamps & Tools",
    description="LogicMojo Data Science Course covers algorithms, tools, and projects very well to build foundation.",
    resource_name="LogicMojo Course",
    resource_url="https://logicmojo.com/datascience-course/"
)

print(f"Successfully created Roadmap: {ds_roadmap.title} with {ds_roadmap.steps.count()} functional links!")
