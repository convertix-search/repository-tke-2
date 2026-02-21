from django.template.loader import render_to_string
from django.core.mail import EmailMessage


def send_email(subject, _from, to, template, context, cc=None, bcc=None, reply_to=None):
    email_rendered = render_to_string(template, context)
    email = EmailMessage(subject, email_rendered, from_email=_from, to=to, cc=cc, bcc=bcc, reply_to=reply_to,)
    email.content_subtype = 'html'
    email.send(fail_silently=True)
