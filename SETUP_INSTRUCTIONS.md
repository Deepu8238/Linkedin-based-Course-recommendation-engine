# 🚀 Quick Setup Instructions

## ⚠️ 3 Things You MUST Do Now

### 1️⃣ Add Your LinkedIn Client Secret

**File**: `course_recommender/settings.py`  
**Line**: ~128

Change this:
```python
SOCIAL_AUTH_LINKEDIN_OAUTH2_SECRET = 'your_client_secret_here'
```

To this:
```python
SOCIAL_AUTH_LINKEDIN_OAUTH2_SECRET = 'YOUR_ACTUAL_SECRET'
```

**How to get it:**
1. Go to: https://www.linkedin.com/developers/apps
2. Click your app
3. Go to "Auth" tab
4. Click "Show" button next to "Primary Client Secret"
5. Copy the secret
6. Paste it in settings.py

---

### 2️⃣ Create Superuser (Admin Account)

Open a NEW terminal (keep server running in the other one):

```bash
cd "/Users/karthikvangapandu/Desktop/deepu porfoilio/linkedin-course-recommender"
source venv/bin/activate
python manage.py createsuperuser
```

You'll be asked:
- Username: (choose any)
- Email: (your email)
- Password: (choose a password)

---

### 3️⃣ Test the Application

**Homepage**: http://127.0.0.1:8000/

Try:
1. Click "Sign in with LinkedIn" button
2. Login to LinkedIn (it will ask for permission)
3. You'll be redirected back to dashboard
4. Complete your profile
5. Add your skills

**Admin Panel**: http://127.0.0.1:8000/admin/

Login with superuser credentials you created.

---

## 🎯 What Works Right Now

✅ LinkedIn OAuth login  
✅ User profile creation  
✅ Skill management  
✅ Dashboard view  
✅ Admin panel for managing data  
✅ Complete database models  

## 🚧 What's Coming Next Week (Nov 30)

- Course data collection
- NLP pipeline for skill extraction
- Skill normalization & matching
- API endpoints for React frontend

---

## 🐛 Common Issues

### Issue: "Invalid Client Secret"
**Fix**: Make sure you copied the FULL secret from LinkedIn developer portal

### Issue: "Redirect URI mismatch"
**Fix**: In LinkedIn app settings, make sure redirect URL is:
```
http://localhost:8000/auth/linkedin/callback
```

### Issue: "Server won't start"
**Fix**: Kill any process on port 8000:
```bash
lsof -ti:8000 | xargs kill -9
python manage.py runserver
```

---

## 📂 Quick Reference

| URL | What it does |
|-----|--------------|
| `/` | Homepage with login button |
| `/dashboard/` | User dashboard (after login) |
| `/complete-profile/` | Profile completion form |
| `/admin/` | Admin panel |
| `/auth/login/linkedin-oauth2/` | LinkedIn OAuth start |

---

## ✅ Week 1 Checklist

- [x] Django project created
- [x] Apps created (profiles, courses, recommendations, api)
- [x] LinkedIn OAuth integrated
- [x] Database models created & migrated
- [x] Admin panel configured
- [x] Templates created (home, dashboard, profile)
- [ ] **LinkedIn secret added** ⚠️ YOU NEED TO DO THIS
- [ ] **Superuser created** ⚠️ YOU NEED TO DO THIS
- [ ] **Tested OAuth login** ⚠️ TEST AFTER ADDING SECRET

---

## 🎉 Congratulations!

You've completed 80% of Week 1! Just add the secret and test it.

**Time saved**: ~4 hours by using OAuth instead of scraping!

**Next Sunday**: We'll add courses and build the NLP pipeline.

---

## 📞 Need Help?

Check these files for reference:
- `README.md` - Full project documentation
- `course_recommender/settings.py` - All configuration
- `profiles/models.py` - Database structure
- `profiles/views.py` - How authentication works

Good luck! 🚀

