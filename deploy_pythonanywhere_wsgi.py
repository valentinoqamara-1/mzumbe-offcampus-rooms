"""
PythonAnywhere WSGI config template for Mzumbe Off-Campus Rooms.

Copy the contents of this file into the WSGI configuration file shown in the
PythonAnywhere Web tab (e.g. /var/www/<username>_pythonanywhere_com_wsgi.py),
then update USERNAME and REPO below.
"""
import os
import sys

USERNAME = 'your_pythonanywhere_username'
REPO = 'mzumbe_offcampus'  # folder name after git clone

path = f'/home/{USERNAME}/{REPO}'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
# Set these in the PythonAnywhere Web tab (Environment variables) or uncomment:
# os.environ.setdefault('DJANGO_DEBUG', '0')
# os.environ.setdefault('DJANGO_SECRET_KEY', 'replace-with-a-long-random-secret')
# os.environ.setdefault('DJANGO_ALLOWED_HOSTS', f'{USERNAME}.pythonanywhere.com')
# os.environ.setdefault('DJANGO_CSRF_TRUSTED_ORIGINS', f'https://{USERNAME}.pythonanywhere.com')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
