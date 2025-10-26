import os
import sys
from pathlib import Path

# Ensure project root is on sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_11256021.settings')

import django
django.setup()

from django.contrib.auth import get_user_model

def create_superuser(username: str, email: str, password: str):
    User = get_user_model()
    if User.objects.filter(username=username).exists():
        u = User.objects.get(username=username)
        u.email = email
        u.is_staff = True
        u.is_superuser = True
        u.set_password(password)
        u.save()
        print(f"Updated existing user '{username}' as superuser.")
    else:
        User.objects.create_superuser(username=username, email=email, password=password)
        print(f"Created superuser '{username}'.")


if __name__ == '__main__':
    # Credentials provided by user
    username = 'kumo'
    email = '11256021@ntub.edu.tw'
    password = 'kumo4532'

    create_superuser(username, email, password)
