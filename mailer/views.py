from django.shortcuts import render
from django.core.mail import send_mail
from .forms import EmailForm
from django.conf import settings

def send_email_view(request):
    sent = False
    if request.method == 'POST':
        form = EmailForm(request.POST)
        if form.is_valid():
            send_mail(
                form.cleaned_data['subject'],
                form.cleaned_data['message'],
                settings.EMAIL_HOST_USER,
                [form.cleaned_data['recipient']],
                fail_silently=False,
            )
            sent = True
    else:
        form = EmailForm()
    return render(request, 'mailer/send_email.html', {'form': form, 'sent': sent})
