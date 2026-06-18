# 🎓 SkillUp AI - LinkedIn Course Recommendation System

An intelligent course recommendation system that uses LinkedIn OAuth to analyze user profiles and recommend personalized courses using AI and NLP.

## 🚀 Features

- ✅ **LinkedIn OAuth Integration** - Secure one-click sign-in
- ✅ **User Profile Management** - Skills, experience, and education tracking
- ✅ **Course Database** - Support for multiple platforms (deeplearning ai,simplilearn)
- ✅ **AI-Powered Recommendations** - Coming in Week 3!
- ✅ **Skill Gap Analysis** - Identify missing skills for career growth
- ✅ **Beautiful Dashboard** - Clean, modern UI

## 📋 Tech Stack

- **Backend**: Django 5.2.8, Django REST Framework
- **Authentication**: LinkedIn OAuth 2.0 (social-auth-app-django)
- **Database**: SQLite (development), PostgreSQL (production)
- **ML/NLP**: scikit-learn, NLTK, spaCy, Transformers (BERT)
- **Frontend**: HTML/CSS (Week 4: React.js + Tailwind)

## 🛠️ Installation & Setup

### 1. Clone & Navigate

```bash
cd "/Users/karthikvangapandu/Desktop/deepu porfoilio/linkedin-course-recommender"
```

### 2. Activate Virtual Environment

```bash
source venv/bin/activate
```

### 3. Install Dependencies (if needed)

```bash
pip install -r requirements.txt
```

### 4. Configure LinkedIn OAuth

Open `course_recommender/settings.py` and update:

```python
# Line 127-128
SOCIAL_AUTH_LINKEDIN_OAUTH2_KEY = '86omih5ha97psr'  # Already set
SOCIAL_AUTH_LINKEDIN_OAUTH2_SECRET = 'YOUR_CLIENT_SECRET_HERE'  # ⚠️ ADD YOUR SECRET
```

**To get your Client Secret:**
1. Go to: https://www.linkedin.com/developers/apps
2. Click on your app
3. Go to "Auth" tab
4. Click "Show" next to "Primary Client Secret"
5. Copy and paste it into settings.py

### 5. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow prompts to create admin credentials.

### 6. Run the Server

```bash
python manage.py runserver
```

Server will start at: `http://127.0.0.1:8000/¯	`

## 🎯 Usage

### For Users:

1. **Homepage**: `http://127.0.0.1:8000/`
2. Click **"Sign in with LinkedIn"**
3. Authorize the app
4. Complete your profile (add skills, career goals)
5. View your dashboard

### For Admins:

1. **Admin Panel**: `http://127.0.0.1:8000/admin/`
2. Login with superuser credentials
3. Manage users, skills, courses, etc.

## 📁 Project Structure

```
linkedin-course-recommender/
├── course_recommender/       # Main Django project
│   ├── settings.py          # Configuration (LinkedIn OAuth here!)
│   └── urls.py              # URL routing
├── profiles/                # User profiles app
│   ├── models.py            # UserProfile, Skill, Experience, Education
│   ├── views.py             # Authentication & profile views
│   ├── admin.py             # Admin panel configuration
│   └── templates/           # HTML templates
├── courses/                 # Course management app
│   ├── models.py            # Course, CourseReview, CoursePlatform
│   └── admin.py             # Course admin
├── recommendations/         # ML recommendation engine (Week 3)
├── api/                     # REST API endpoints (Week 2-3)
└── manage.py               # Django management script
```

## 🗓️ Development Timeline (5 Sundays)

### ✅ Week 1 (Nov 23, 2025) - COMPLETED TODAY!
- [x] Django project setup
- [x] LinkedIn OAuth integration
- [x] User profile models
- [x] Course models
- [x] Basic authentication flow
- [x] Dashboard UI

### 🔜 Week 2 (Nov 30, 2025)
- [ ] Course data collection (scrape/API)
- [ ] NLP pipeline (NER, TF-IDF)
- [ ] Skill extraction & normalization
- [ ] REST API endpoints

### 🔜 Week 3 (Dec 7, 2025)
- [ ] Recommendation algorithms (Content-based, Collaborative filtering)
- [ ] BERT/Sentence-BERT integration
- [ ] Skill gap analysis
- [ ] Course ranking system

### 🔜 Week 4 (Dec 14, 2025)
- [ ] React frontend
- [ ] Course cards & recommendations UI
- [ ] Sentiment analysis (VADER)

### 🔜 Week 5 (Dec 21, 2025)
- [ ] Testing & optimization
- [ ] Deployment (Docker + AWS/GCP)
- [ ] Documentation & demo

## 🔑 Important Files

| File | Purpose |
|------|---------|
| `settings.py` | **⚠️ Add LinkedIn secret here!** |
| `profiles/models.py` | User data models |
| `courses/models.py` | Course data models |
| `profiles/views.py` | Authentication logic |
| `profiles/templates/` | HTML pages |

## 🐛 Troubleshooting

### LinkedIn OAuth Error
- Make sure redirect URL in LinkedIn app = `http://localhost:8000/auth/linkedin/callback`
- Check that Client Secret is set in settings.py

### Migrations Error
```bash
python manage.py makemigrations
python manage.py migrate
```

### Server Not Starting
- Check if port 8000 is free
- Or use: `python manage.py runserver 8080`

## 📚 Next Steps

1. **Add your LinkedIn Client Secret** to `settings.py`
2. **Create superuser** with `python manage.py createsuperuser`
3. **Test LinkedIn login** on homepage
4. **Explore admin panel** at `/admin/`
5. **Add sample courses** via admin panel

## 🎯 Accuracy Goal

Target: **90-94%** recommendation accuracy using ensemble of:
- Content-based filtering
- Collaborative filtering (SVD + NCF)
- BERT semantic matching
- Bayesian ranking

## 📞 Support

Built by: Karthik Vangapandu  
Project Timeline: 5 Sundays (Nov 23 - Dec 21, 2025)

---

**Status**: ✅ Week 1 Complete - OAuth & Database Ready!  
**Next**: Week 2 - NLP & Course Data Collection

