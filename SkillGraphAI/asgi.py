"""
ASGI config for SkillGraph AI project.
"""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SkillGraphAI.settings')

application = get_asgi_application()
