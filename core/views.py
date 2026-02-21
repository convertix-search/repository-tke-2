from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.clickjacking import xframe_options_exempt
from core.forms import LeadForm
from core.models import Form, FormAnswered, Upholstery, Backrest, Rail, UpholsteryType, Combination


@csrf_exempt
@xframe_options_exempt
def index(request):
    form_id = request.GET.get('form_id')
    if form_id:
        form = Form.objects.get(pk=form_id)
    else:
        form = Form.objects.all().first()

    context = {'form': form}

    if request.POST:
        # Create the Lead
        lead_form = LeadForm(request.POST)
        if lead_form.is_valid():
            lead = lead_form.save()

            # Create the Form Answered
            form_answered = FormAnswered.objects.create(
                lead=lead,
                form=form,
                combination_id=request.POST['combination'],
                ip_address=get_client_ip(request)
            )

            # Send notification email to the administrators
            form_answered.send_mail_to_admins()

            return redirect('thank_you', form_id=form_answered.id)

    context.update({
        'upholstery_types': UpholsteryType.objects.all(),
        'upholsteries': Upholstery.objects.filter(active=True),
        'backrests': Backrest.objects.filter(active=True),
        'rails': Rail.objects.filter(active=True),
        'combination': Combination.objects.filter(default=True).first()
    })
    return render(request, 'core/configurator.html', context)


@csrf_exempt
@xframe_options_exempt
def get_combination(request):
    combination = Combination.objects.get(
        upholstery_id=request.GET['upholstery'],
        backrest_id=request.GET['backrest'],
        rail_id=request.GET['rail'],
    )
    context = {
        'combination': combination
    }
    return render(request, 'core/combination.html', context)


@csrf_exempt
@xframe_options_exempt
def thank_you(request, form_id):
    form_answered = FormAnswered.objects.get(pk=form_id)
    context = {
        'form_answered': form_answered,
        'form': form_answered.form
    }
    return render(request, 'core/thank-you.html', context)


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[-1].strip()
    elif request.META.get('HTTP_X_REAL_IP'):
        ip = request.META.get('HTTP_X_REAL_IP')
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

