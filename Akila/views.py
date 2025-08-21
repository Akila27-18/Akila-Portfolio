from django.shortcuts import render, redirect

# Sample project data (static for now)
def get_projects():
    return [
        {"name": "Lotus Boutique", "url": "https://akila27-18.github.io/Lotus-Boutique/index.html", "image": "LB-logo.jpeg"},
        {"name": "Nutrition Website", "url": "https://akila27-18.github.io/Nutrition/index.html", "image": "nutrition.jpg"},
        {"name": "Organic Farming Website", "url": "https://akila27-18.github.io/OrganicFarming", "image": "farming.png"},
        {"name": "Vetri Supermarket Billing Layout", "url": "https://akila27-18.github.io/billing", "image": "supermarket.jpg"},
        {"name": "Employee Payslip", "url": "https://akila27-18.github.io/payslip/", "image": "employee.jpg"},
        {"name": "Grocery Ecommerce Website", "url": "https://akila27-18.github.io/Grocery", "image": "grocery.jpg"},
        {"name": "Zahirx Service Website", "url": "https://akila27-18.github.io/Zahirx", "image": "zahirx.jpg"},
        {"name": "Medical Billing", "url": "https://akila27-18.github.io/medicalbilling", "image": "Medical.png"},
        {"name": "Wedding Invitation Website", "url": "https://akila27-18.github.io/Wedding-Invitation/", "image": "wedding.png"},
        {"name": "Online Cooking Website", "url": "https://online-cooking-q4eh.onrender.com", "image": "cooking.png"},
        {"name": "Baby Products Website", "url": "https://baby-bliss-1.onrender.com", "image": "baby.png"},
        {"name": "Bakery Website", "url": "https://bakery-website-rfc9.onrender.com/", "image": "bakery.png"},
    ]
skills = [
    ('Python', 'bx bxl-python', '#3776ab', 90),
    ('Django & Flask', 'bx bx-server', '#28a745', 85),
    ('SQL', 'bx bx-data', '#ff6347', 90),
    ('Tkinter', 'bx bx-desktop', '#6f42c1', 85),
    ('JavaScript', 'bx bxl-javascript', '#f7df1e', 80),
    ('HTML', 'bx bxl-html5', '#e34c26', 90),
    ('CSS', 'bx bxl-css3', '#264de4', 90),
    ('Bootstrap', 'bx bxl-bootstrap', '#563d7c', 85),
]


# Home Page
def home(request):
    return render(request, 'index.html')

# About Page
def about(request):
    return render(request, 'about.html', {'skills': skills})



# Projects Page
def projects_page(request):
    projects = get_projects()
    return render(request, 'projects.html', {'projects': projects})

# views.py
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

# Contact Page
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # Email to YOU
            subject = f"New contact form submission from {name}"
            body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
            send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [settings.EMAIL_HOST_USER])

            # Email to USER
            user_subject = "Thanks for reaching out!"
            user_body = (
                f"Hi {name},\n\n"
                f"Thanks for contacting me. I’ve received your message:\n\n{message}\n\n"
                f"I’ll reply as soon as possible.\n\n"
                f"- Akila"
            )
            send_mail(user_subject, user_body, settings.DEFAULT_FROM_EMAIL, [email])

            # Redirect to Thank You page
            return redirect('thankyou')
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})


# Thank You Page
def thankyou(request):
    return render(request, 'thankyou.html')

from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa

def download_resume(request):
    # Render HTML template with resume data
    html = render_to_string('resume_template.html', {
        'name': 'Akila B',
        'contact': '+91-9445728379',
        'email': 'kesavanakila08@gmail.com',
        'address': 'No.7/4B/2 West Mada Street, Kaladipet, Tiruvottiyur, Chennai - 600019',
        # Add other fields as needed
    })
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Akila_B_Resume.pdf"'
    
    # Convert HTML to PDF
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')
    return response
