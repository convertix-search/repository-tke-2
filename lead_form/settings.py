from lead_form.settings_dev import *

DEBUG = False

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'stairlift',
        'USER': 'stairlift',
        'PASSWORD': 'FQgazfcbaa5aovaNG5NX',
    }
}

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'storage/static')

STATICFILES_DIRS = [
                #    os.path.join(BASE_DIR, 'static'),
                        ]
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'storage/media')

# SPAIN ACCOUNT
# EMAIL_HOST = 'in-v3.mailjet.com'
# EMAIL_PORT = 587
# EMAIL_USE_SSL = False
# EMAIL_HOST_USER = '31cc14ee5abeab4fb4fd8b36e4c79f06'
# EMAIL_HOST_PASSWORD = 'c7fe5ee995ee734d0008ea4e12805da2'

# CONVERTIX ACCOUNT
EMAIL_HOST = 'in-v3.mailjet.com'
EMAIL_PORT = 587
EMAIL_USE_SSL = False
EMAIL_HOST_USER = 'e18209e75c64ac13a7c3a70abbc37b80'
EMAIL_HOST_PASSWORD = '5c05557b967245036c1d4edf7bd87610'

import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

sentry_sdk.init(
        dsn="https://728893dfef28432582b0773e72aa99c9@o983718.ingest.sentry.io/6252533",

        integrations=[DjangoIntegration()],

        # Set traces_sample_rate to 1.0 to capture 100%
        # of transactions for performance monitoring.
        # We recommend adjusting this value in production.
        traces_sample_rate=0.1,

        # If you wish to associate users to errors (assuming you are using
        # django.contrib.auth) you may enable sending PII data.
        send_default_pii=True
)
