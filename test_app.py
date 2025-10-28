import unittest
from app import app

class TestPortfolio(unittest.TestCase):
    def setUp(self):
        # Set up the test client
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_home_page(self):
        # Test if the home page loads
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Mohammed Jameel', response.data)  # Check for your name

    def test_projects_page(self):
        # Test if the projects page loads
        response = self.client.get('/projects')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Thomson Reuters Sales Performance Dashboard', response.data)  # Check for latest project

    def test_blog_page(self):
        # Test if the blog page loads
        response = self.client.get('/blog')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Coming soon', response.data)  # Check for placeholder

    def test_resume_page(self):
        # Test if the resume page loads and contains biodata
        response = self.client.get('/resume')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'8 years at Thomson Reuters', response.data)  # Check for summary

    def test_contact_page(self):
        # Test if the contact page loads
        response = self.client.get('/contact')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Contact Me', response.data)

    def test_contact_form_submission(self):
        # Test contact form submission
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'message': 'This is a test message'
        }
        response = self.client.post('/contact', data=data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Thank You!', response.data)  # Check for thank-you page

    def test_thankyou_page(self):
        # Test if the thank-you page loads directly
        response = self.client.get('/thankyou')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Thank you for your message', response.data)

if __name__ == '__main__':
    unittest.main()