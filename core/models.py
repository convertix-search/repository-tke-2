from django.db import models
from core.utils import send_email
from constance import config


# -------FORM TEMPLATES START

class Form(models.Model):
    name = models.CharField(max_length=128)
    subtitle = models.CharField(max_length=128, blank=True)
    text1 = models.CharField(max_length=512, blank=True)
    text2 = models.CharField(max_length=512, blank=True)
    subject = models.CharField(max_length=128, blank=True)
    contact_form_title = models.CharField(max_length=128, blank=True)
    contact_form_button_title = models.CharField(max_length=128, blank=True)
    brand_name = models.CharField(max_length=128, blank=True)
    created = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    order = models.IntegerField(default=0)
    contact_people = models.ManyToManyField('core.FormContactPerson', blank=True)
    external_thank_you_page = models.URLField(blank=True, null=True)
    thank_you_title = models.CharField(blank=True, max_length=200)
    thank_you_text = models.TextField(blank=True, max_length=2000)
    thank_you_image = models.ImageField(null=True, blank=True, upload_to='thankyou/')

    class Meta:
        verbose_name = 'Formulario'
        verbose_name_plural = 'Formularios'
        ordering = ['order']

    def __str__(self):
        return u'{}'.format(self.name)


# -------FORM TEMPLATES END


# -------LEAD START

class Lead(models.Model):
    first_name = models.CharField(max_length=64)
    last_name = models.CharField(max_length=64, blank=True)
    postal_code = models.CharField(max_length=16, blank=True)
    address = models.CharField(max_length=128, blank=True)
    location = models.CharField(max_length=128, blank=True)
    phone = models.CharField(max_length=16)
    email = models.EmailField(blank=True)
    created = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    class Meta:
        verbose_name = 'Lead'
        verbose_name_plural = 'Leads'
        ordering = ['-created', 'first_name', 'last_name']

    def __str__(self):
        return u'{} {}'.format(self.first_name, self.last_name)


class FormAnswered(models.Model):
    lead = models.ForeignKey('core.Lead', on_delete=models.CASCADE)
    form = models.ForeignKey('core.Form', on_delete=models.CASCADE)
    combination = models.ForeignKey('core.Combination', on_delete=models.CASCADE, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    accept_privacy_policy = models.BooleanField(default=True)
    ip_address = models.GenericIPAddressField()

    class Meta:
        verbose_name = 'Formulario contestado'
        verbose_name_plural = 'Formularios contestados'
        ordering = ['created']

    def __str__(self):
        return u'{} - {}'.format(self.lead, self.form)

    def send_mail_to_admins(self):
        managers = self.form.contact_people.all()
        managers = list(manager.email for manager in managers)
        context = {
            'lead': self.lead,
            'form': self
        }
        send_email(
            subject='%s: #%s' % (self.form.subject, self.id),
            _from=config.FROM_EMAIL,
            to=managers,
            template='core/emails/communicate_lead_to_admin.html',
            context=context
        )


# -------LEAD END


class FormContactPerson(models.Model):
    first_name = models.CharField(max_length=64, blank=True)
    last_name = models.CharField(max_length=64, blank=True)
    phone = models.CharField(max_length=16, blank=True)
    email = models.EmailField(max_length=64, unique=True)

    class Meta:
        verbose_name = 'Persona de contacto contact person'
        verbose_name_plural = 'Personas de contacto'
        ordering = ['email']

    def __str__(self):
        return u'{}'.format(self.email)


class UpholsteryType(models.Model):
    name = models.CharField(max_length=64)
    order = models.IntegerField(default=0)

    class Meta:
        verbose_name = u'Tipo de tapicería'
        verbose_name_plural = 'Tipos de tapicería'
        ordering = ['order']

    def __str__(self):
        return u'{}'.format(self.name)


class Upholstery(models.Model):
    name = models.CharField(max_length=64)
    image = models.ImageField('Imagen de muestra', null=True, blank=True, upload_to='upholstery/')
    type = models.ForeignKey(UpholsteryType, on_delete=models.CASCADE)
    order = models.IntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        verbose_name = u'Tapicería'
        verbose_name_plural = 'Tapicerías'
        ordering = ['order']

    def __str__(self):
        return u'{} {}'.format(self.type, self.name)


class Backrest(models.Model):
    name = models.CharField(max_length=64)
    image = models.ImageField('Imagen de muestra', null=True, blank=True, upload_to='backrest/')
    order = models.IntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        verbose_name = u'Respaldo'
        verbose_name_plural = 'Respaldos'
        ordering = ['order']

    def __str__(self):
        return u'{}'.format(self.name)


class Rail(models.Model):
    name = models.CharField(max_length=64)
    image = models.ImageField('Imagen de muestra', null=True, blank=True, upload_to='rail/')
    order = models.IntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        verbose_name = u'Raíl'
        verbose_name_plural = u'Raíles'
        ordering = ['order']

    def __str__(self):
        return u'{}'.format(self.name)


class Combination(models.Model):
    name = models.CharField(max_length=64, blank=True)
    upholstery = models.ForeignKey(Upholstery, on_delete=models.CASCADE)
    backrest = models.ForeignKey(Backrest, on_delete=models.CASCADE)
    rail = models.ForeignKey(Rail, on_delete=models.CASCADE)
    image1 = models.ImageField(u'Frente', null=True, blank=True, upload_to='combination/')
    image2 = models.ImageField(u'Derecha', null=True, blank=True, upload_to='combination/')
    image3 = models.ImageField(u'Izquierda', null=True, blank=True, upload_to='combination/')
    image4 = models.ImageField(u'Atrás', null=True, blank=True, upload_to='combination/')
    image5 = models.ImageField(u'Raíl', null=True, blank=True, upload_to='combination/')
    image6 = models.ImageField(u'Giro decha', null=True, blank=True, upload_to='combination/')
    image7 = models.ImageField(u'Giro izquierda', null=True, blank=True, upload_to='combination/')
    order = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    default = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Combinación'
        verbose_name_plural = 'Combinaciones'
        ordering = ['order']
        unique_together = ('upholstery', 'backrest', 'rail')

    def __str__(self):
        return u'{}'.format(self.name)




