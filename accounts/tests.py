"""Integration tests for SkillGraph AI core workflows."""
from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from accounts.models import UserProfile
from careers.models import CareerRole
from careers.services import generate_career_recommendations, select_career
from resumes.models import ExtractedSkill


class AuthenticationWorkflowTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.username = 'workflow_user'
        User.objects.filter(username=self.username).delete()

    def test_registration_login_logout_flow(self):
        response = self.client.post(reverse('accounts:register'), {
            'username': self.username,
            'email': 'workflow@example.com',
            'password1': 'SecurePass123!',
            'password2': 'SecurePass123!',
            'branch': 'CSE',
            'year_of_study': 3,
            'cgpa': 8.5,
        }, follow=True)
        self.assertTrue(User.objects.filter(username=self.username).exists())
        self.assertRedirects(response, reverse('accounts:login'))

        response = self.client.post(reverse('accounts:login'), {
            'username': self.username,
            'password': 'wrongpass',
        }, follow=True)
        self.assertContains(response, 'Invalid username or password')

        response = self.client.post(reverse('accounts:login'), {
            'username': self.username,
            'password': 'SecurePass123!',
        }, follow=True)
        self.assertRedirects(response, reverse('dashboard:dashboard'))

        response = self.client.post(reverse('accounts:logout'), follow=True)
        self.assertRedirects(response, reverse('accounts:login'))

    def test_protected_dashboard_redirects(self):
        response = self.client.get(reverse('dashboard:dashboard'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)


class CareerWorkflowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('career_user', 'career@example.com', 'SecurePass123!')
        UserProfile.objects.get_or_create(user=self.user)
        from django.core.management import call_command
        call_command('seed_careers', verbosity=0)

    def test_career_recommendation_and_dashboard(self):
        for skill in ['Python', 'SQL', 'Machine Learning', 'Java']:
            ExtractedSkill.objects.create(user=self.user, skill_name=skill)

        generate_career_recommendations(self.user)
        career = CareerRole.objects.first()
        select_career(self.user, career)

        self.client.login(username='career_user', password='SecurePass123!')
        response = self.client.get(reverse('dashboard:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dashboard')
        self.assertContains(response, career.role_name)
