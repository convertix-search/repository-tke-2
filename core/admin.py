from django.contrib import admin

# Register your models here.
from core.models import Lead, Form, FormAnswered, FormContactPerson, UpholsteryType, Upholstery, Backrest, Rail, \
    Combination


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    search_fields = ('first_name', 'last_name', 'email', 'phone')
    list_display = ('first_name', 'last_name', 'phone', 'email', 'created')
    list_filter = ('created', 'formanswered__form__subject')


@admin.register(Form)
class FormAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    list_display = ('id', 'name', 'subtitle', 'subject', 'contact_form_title', 'order', 'created')
    list_filter = ('created',)
    filter_horizontal = ('contact_people',)


@admin.register(FormAnswered)
class FormAnsweredAdmin(admin.ModelAdmin):
    search_fields = ('lead__first_name',)
    list_display = ('lead', 'form', 'accept_privacy_policy', 'ip_address', 'created')
    list_filter = ('created', 'accept_privacy_policy', 'form__subject')
    readonly_fields = ('accept_privacy_policy', 'ip_address')


@admin.register(FormContactPerson)
class FormContactPersonAdmin(admin.ModelAdmin):
    search_fields = ('first_name', 'last_name', 'phone', 'email',)
    list_display = ('email', 'first_name', 'last_name', 'email', 'phone')


@admin.register(UpholsteryType)
class UpholsteryTypeAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    list_display = ('name', 'order',)


@admin.register(Upholstery)
class UpholsteryAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    list_display = ('name', 'type', 'order', 'active',)
    list_filter = ('active',)


@admin.register(Backrest)
class BackrestAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    list_display = ('name', 'order', 'active',)
    list_filter = ('active',)


@admin.register(Rail)
class RailAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    list_display = ('name', 'order', 'active',)
    list_filter = ('active',)


@admin.register(Combination)
class CombinationAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    list_display = ('name', 'upholstery', 'backrest', 'rail', 'default', 'active', 'order',)
    list_filter = ('active', 'upholstery', 'backrest', 'rail',)
