# 🚀 AI-Powered Data Science Portfolio - Mohammed Jameel

A professional, interactive portfolio website built with Flask, featuring generative AI effects, animated backgrounds, and click-triggered sound effects.

## ✨ Features

- 🎨 **Glassmorphism Design** - Modern UI with backdrop blur effects
- 🤖 **AI Neural Network Background** - Animated particles and connections
- 🔊 **Generative Sound Effects** - Click-triggered audio using Tone.js (optional)
- 📱 **Fully Responsive** - Works on all devices
- ⚡ **Fast & Lightweight** - Optimized performance
- 🎯 **Project Filtering** - Dynamic project categorization
- 📊 **Interactive Dashboards** - Showcase of data science work

## 📁 Project Structure

```
portfolio/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── templates/             # HTML templates
│   ├── base.html         # Base layout with AI effects
│   ├── index.html        # Home page
│   ├── projects.html     # Projects showcase
│   ├── resume.html       # Resume/CV
│   ├── blog.html         # Blog articles
│   ├── contact.html      # Contact form
│   └── thankyou.html     # Thank you page
├── static/               # Static assets
│   ├── css/
│   ├── js/
│   └── images/          # Project screenshots
└── data/                # Optional: datasets
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <your-repo-url>
cd portfolio

# Or simply navigate to your project folder
cd portfolio
```

### Step 2: Create Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5001/`

## 🎯 Fixed Issues

### ✅ Sound Effects
- **FIXED**: Sound now only plays on **click**, not on hover or cursor movement
- **FIXED**: Sound starts **muted** by default
- Click the 🔇 button in bottom-right to enable sound effects

### ✅ Navigation
- **FIXED**: All navigation links now use proper Flask routes
- Changed from `{{ url_for() }}` to direct paths for reliability
- Active page highlighting works correctly

### ✅ Projects Page
- **COMPLETED**: Full professional projects showcase
- Added filtering by category (Power BI, ML, Analytics, Automation)
- Animated project cards with stats and highlights
- 8 complete project case studies included

## 🎨 Customization

### Adding Your Project Images

1. Create `static/images/` folder if it doesn't exist
2. Add your screenshots: `sales_dashboard.png`, etc.
3. Images will auto-hide if not found (no broken image icons)

### Modifying Colors

Edit the CSS variables in `base.html`:

```css
:root {
    --primary: #6366f1;      /* Main blue */
    --secondary: #8b5cf6;    /* Purple */
    --accent: #ec4899;       /* Pink */
    --dark: #0f172a;         /* Dark background */
    --light: #f8fafc;        /* Light text */
}
```

### Adding New Pages

1. Create new HTML template in `templates/`
2. Add route in `app.py`:

```python
@app.route('/newpage')
def newpage():
    return render_template('newpage.html')
```

3. Add navigation link in `base.html`

## 🔊 Sound System

The portfolio includes optional generative sound effects using Tone.js:

- **Click sounds** - Plays when clicking buttons/links
- **Success sounds** - Plays on form submissions
- **Starts MUTED** - User must enable by clicking sound button
- **Non-intrusive** - Only triggers on actual clicks

### Disabling Sound Completely

Remove or comment out the Tone.js script section in `base.html`

## 📊 Technologies Used

### Backend
- Flask 3.0.0
- Python 3.8+

### Frontend
- HTML5
- CSS3 (Glassmorphism, Animations)
- Vanilla JavaScript
- Tone.js (Sound effects)

### Data Science Tools
- Power BI
- Python (pandas, NumPy, scikit-learn)
- SQL
- Machine Learning

## 🚀 Deployment Options

### Option 1: Heroku

```bash
# Add Procfile
echo "web: python app.py" > Procfile

# Add runtime.txt
echo "python-3.11.0" > runtime.txt

# Deploy
heroku create your-portfolio-name
git push heroku main
```

### Option 2: PythonAnywhere

1. Upload files to PythonAnywhere
2. Create new web app (Flask)
3. Set working directory
4. Reload web app

### Option 3: Render

1. Connect your GitHub repo
2. Select "Web Service"
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `python app.py`

## 📝 Updating Content

### Home Page (index.html)
- Edit skills, certifications, and about section
- Modify typing animation phrases
- Update statistics

### Projects (projects.html)
- Add/remove project cards
- Update project details, stats, and highlights
- Change filtering categories

### Resume (resume.html)
- Update work experience
- Modify skills and certifications
- Add new projects

### Blog (blog.html)
- Add new blog posts
- Update featured article
- Modify topics

## 🎓 Learning Resources

This portfolio demonstrates:
- Flask web framework
- Responsive design
- CSS animations
- JavaScript interactivity
- Glassmorphism effects
- Sound design
- Portfolio best practices

## 📧 Contact

**Mohammed Jameel**
- Email: gulshanjameel@gmail.com
- Phone: +91 8019301957
- Location: Hyderabad, India
- LinkedIn: [mohammed-jameel-2866028](https://www.linkedin.com/in/mohammed-jameel-2866028/)

## 📄 License

This project is open source and available for personal and commercial use.

## 🙏 Acknowledgments

- Thomson Reuters for professional experience
- Data Science community for inspiration
- Tone.js for sound synthesis
- Claude AI for development assistance

---

**Made with ❤️ by Mohammed Jameel | Data Scientist | Power BI Expert**