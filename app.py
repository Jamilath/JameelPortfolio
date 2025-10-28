from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/projects')
def projects():
    """Projects showcase page"""
    return render_template('projects.html')

@app.route('/resume')
def resume():
    """Resume/CV page"""
    return render_template('resume.html')

@app.route('/blog')
def blog():
    """Blog articles page"""
    return render_template('blog.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact form page"""
    if request.method == 'POST':
        name = request.form.get('name', '')
        email = request.form.get('email', '')
        subject = request.form.get('subject', '')
        message = request.form.get('message', '')
        
        # Log the contact form submission
        print("=" * 50)
        print("📧 NEW CONTACT FORM SUBMISSION")
        print("=" * 50)
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Subject: {subject}")
        print(f"Message: {message}")
        print("=" * 50)
        
        # ✅ REDIRECT TO THANK YOU PAGE
        return redirect(url_for('thankyou'))
    
    return render_template('contact.html')

@app.route('/thankyou')
def thankyou():
    """Thank you page after form submission"""
    return render_template('thankyou.html')

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    """Handle 500 errors"""
    return render_template('index.html'), 500

if __name__ == '__main__':
    # Development server settings
    app.run(
        debug=True,
        port=5001,
        host='0.0.0.0',
        use_reloader=False
    )