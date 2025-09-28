# settings.py

import os # <-- IMPORTANTE!

# ... outras configurações

DATABASES = {
    'default': {
        # *** ESTE É O DRIVER DO POSTGRESQL! ***
        'ENGINE': 'django.db.backends.postgresql', 
        
        'NAME': os.environ.get('DB_NAME', 'plataforma_db'),
        'USER': os.environ.get('DB_USER', 'userdb'),
        'PASSWORD': os.environ.get('DB_PASSWORD', 'password123'),
        'HOST': os.environ.get('DB_HOST', 'db'), 
        'PORT': '5432',
    }
}
