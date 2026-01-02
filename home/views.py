from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee
from django.http import HttpResponse
from .forms import MyForm  # Import MyForm from your forms module, adjust path if needed
from .models import Product

def home(request):
    products = Product.objects.all()
    return render(request, 'home/home.html', {'products': products})

def contact_page(request):
    return HttpResponse("Contact Page")


def about_page(request):
    return HttpResponse("About Page")


def faq_page(request):
    return HttpResponse("FAQ Page")


def terms_page(request):
    return HttpResponse("Terms Page")


def privacy_page(request):
    return HttpResponse("Privacy Page")


def sitemap_page(request):
    return HttpResponse("Sitemap Page")


def careers_page(request):
    return HttpResponse("Careers Page")


def blog_page(request):
    return HttpResponse("Blog Page")


def help_page(request):
    return HttpResponse("Help Page")


def feedback_page(request):
    return HttpResponse("Feedback Page")


def testimonials_page(request):
    return HttpResponse("Testimonials Page")


def display_home_template(request):
    return render(request, "home/home.html")


def display_listings_template(request):
    return HttpResponse("first name: John, last name: Doe")


def store_home(request):
    return render(request, 'home/home.html')

def add_employee(request):
    if request.method == 'POST':
        form = request.POST
        new_employee = Employee(
            name=form.get('metadata_name'),
            email=form.get('metadata_email'),    
            salary=form.get('metadata_salary'),
        )
        new_employee.save()
        return HttpResponse("Employee Added Successfully")
    return HttpResponse("Add Employee Page")

def set_cookie(request):
    response = HttpResponse("Cookie is set")
    response.set_cookie(
        key='username',
        value='Aishwarya',
        max_age=60*60*24,  # 1 day
        secure=False,
        httponly=True,
        samesite='Lax'
    )
    return response

def get_cookie(request):
    username = request.COOKIES.get('username', 'Guest')
    return HttpResponse(f"Hello {username}")

def delete_cookie(request):
    response = HttpResponse("Cookie Deleted")
    response.delete_cookie('username')
    return response

def my_view(request):
    try:
        # ---------------- POST REQUEST ----------------
        if request.method == 'POST':
            form = MyForm(request.POST)

            if form.is_valid():
                first_name = form.cleaned_data['first_name']
                last_name = form.cleaned_data['last_name']

                user_counter = f"{first_name} {last_name}"

                response = HttpResponse(f"Welcome {user_counter}")
                response.set_cookie(
                    key='user_counter',
                    value=user_counter,
                    max_age=3600,  # 1 hour
                    httponly=True,
                    samesite='Lax'
                )
                return response

        # ---------------- GET REQUEST ----------------
        user_counter = request.COOKIES.get('user_counter')
        expiry_date = request.COOKIES.get('expiry_date')

        if user_counter:
            return HttpResponse(f"User Cookie: {user_counter}")

        if expiry_date:
            return HttpResponse(f"Cookie Expiry Date: {expiry_date}")

        # If no cookies exist → set expiry cookie
        response = HttpResponse("Expiry date cookie set")
        response.set_cookie(
            key='expiry_date',
            value='2024-12-31',
            max_age=86400  # 1 day
        )
        return response

    except Exception as e:
        return HttpResponse(f"An error occurred: {str(e)}")
    
    def products(request):
        return render(request, 'home/products.html')        