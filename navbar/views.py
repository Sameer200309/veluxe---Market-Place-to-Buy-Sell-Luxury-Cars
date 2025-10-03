from django.shortcuts import render, get_object_or_404, redirect
from .models import Car,ExclusiveOfferCategory,AboutBanner, HowItWorks, Presence, Benefit, LuxuryCar, FAQ, ShareDetails, ContactBanner, ContactInfo, ShowroomStat, ShowroomLocation
from .forms import ContactForm
from django.core.mail import send_mail
from django.conf import settings
from .models import (
    ServiceBanner, ServiceFeature, WhyWeExist,
    HowItWorksStep, WorkshopGallery, OneStopShop
)
import razorpay
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt







import hmac
import hashlib
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.conf import settings
from django.core.mail import send_mail

def navbar_view(request):
    return render(request, "navbar/navbar.html")


def cars_by_category(request, category=None):
    if category:
        cars = Car.objects.filter(category=category)
    else:
        cars = Car.objects.all()
    return render(request, "navbar/cars_list.html", {"cars": cars, "category": category})

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    related_cars = Car.objects.filter(category=car.category).exclude(id=car.id)[:3]
    return render(request, "navbar/car_detail.html", {"car": car, "related_cars": related_cars})


def contact_view(request):
    banner = ContactBanner.objects.first()
    contact_infos = ContactInfo.objects.all().order_by("order")
    stats = ShowroomStat.objects.all().order_by("order")
    locations = ShowroomLocation.objects.all()

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            subject = "New Contact Form Submission"
            body = f"""
            Name: {form.cleaned_data['name']}
            Phone: {form.cleaned_data['phone']}
            Email: {form.cleaned_data['email']}
            Location: {form.cleaned_data['location']}
            Message: {form.cleaned_data['message']}
            """
            send_mail(
                subject,
                body,
                settings.EMAIL_HOST_USER,
                ["gnnarwade64@gmail.com"],  # your superuser email
                fail_silently=False,
            )
            return redirect("contact")  # redirect to same page after submit
    else:
        form = ContactForm()

    return render(request, "navbar/contact.html", {
        "banner": banner,
        "contact_infos": contact_infos,
        "stats": stats,
        "locations": locations,
        "form": form,
    })

def exclusive_offers(request):
    categories = ExclusiveOfferCategory.objects.prefetch_related("offers").all()
    return render(request, "navbar/exclusive_offers.html", {"categories": categories})

def services_view(request):
    banner = ServiceBanner.objects.first()
    features = ServiceFeature.objects.all()
    why_exist = WhyWeExist.objects.first()
    how_it_works = HowItWorksStep.objects.all()
    gallery = WorkshopGallery.objects.first()
    one_stop = OneStopShop.objects.first()

    return render(request, "navbar/services.html", {
        "banner": banner,
        "features": features,
        "why_exist": why_exist,
        "how_it_works": how_it_works,
        "gallery": gallery,
        "one_stop": one_stop,
    })

def about(request):
    banner = AboutBanner.objects.first()
    how_it_works = HowItWorks.objects.all()
    presence = Presence.objects.first()
    benefits = Benefit.objects.all()
    luxury_cars = LuxuryCar.objects.all()
    faqs = FAQ.objects.all()

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        brand = request.POST.get("brand")
        model = request.POST.get("model")
        variant = request.POST.get("variant")
        message = request.POST.get("message")

        # Save to DB
        share = ShareDetails.objects.create(
            name=name, email=email, phone=phone,
            brand=brand, model=model, variant=variant,
            message=message
        )

        # Send Email to Superuser
        subject = "New Share Details Submission"
        body = f"""
        Name: {name}
        Email: {email}
        Phone: {phone}
        Brand: {brand}
        Model: {model}
        Variant: {variant}
        Message: {message}
        """
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, ["gnnarwade64@gmail.com"])

        return redirect("about")

    return render(request, "navbar/about.html", {
        "banner": banner,
        "how_it_works": how_it_works,
        "presence": presence,
        "benefits": benefits,
        "luxury_cars": luxury_cars,
        "faqs": faqs,
    })

def collection(request, category=None):
    if category:
        cars = Car.objects.filter(category=category)
    else:
        cars = Car.objects.all()
    return render(request, "navbar/collection.html", {"cars": cars, "category": category})


def payment_page(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'navbar/payment.html', {'car': car})

@csrf_exempt
def create_razorpay_order(request):
    if request.method == "POST":
        selected_option = request.POST.get('payment_option')
        car_name = request.POST.get('car_name')
        buyer_email = request.POST.get('buyer_email')

        amount_map = {
            '50k': 50000 * 100,
            '1lac': 100000 * 100,
        }

        amount = amount_map.get(selected_option, 500000)

        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        data = {"amount": amount, "currency": "INR", "payment_capture": 1}
        order = client.order.create(data=data)

        return render(request, "navbar/checkout.html", {
            "order_id": order["id"],
            "amount": amount,
            "razorpay_key": settings.RAZORPAY_KEY_ID,
            "car_name": car_name,
            "buyer_email": buyer_email,
        })

import textwrap


@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        data = json.loads(request.body)

        razorpay_order_id = data.get('razorpay_order_id')
        razorpay_payment_id = data.get('razorpay_payment_id')
        razorpay_signature = data.get('razorpay_signature')

        generated_signature = hmac.new(
            key=bytes(settings.RAZORPAY_KEY_SECRET, 'utf-8'),
            msg=bytes(razorpay_order_id + "|" + razorpay_payment_id, 'utf-8'),
            digestmod=hashlib.sha256
        ).hexdigest()

        if generated_signature == razorpay_signature:
            car_name = data.get('car_name')
            amount_paise = int(data.get('amount'))
            amount_inr = amount_paise / 100
            buyer_email = data.get('buyer_email')

            # Email to admin
            subject_admin = f"New Payment Received for {car_name}"
            message_admin = textwrap.dedent(f"""
            Payment Successful ✅

            Car Name: {car_name}
            Amount Paid: ₹{amount_inr}
            Buyer Email: {buyer_email}

            Razorpay Payment ID: {razorpay_payment_id}
            """)
            send_mail(subject_admin, message_admin, settings.DEFAULT_FROM_EMAIL, ["gnnarwade64@gmail.com"])

           # Email to buyer
            subject_buyer = "Your Car Reservation is Confirmed ✅"

            message_buyer = textwrap.dedent(f"""
            Dear Customer,

            We are delighted to confirm that your reservation has been successfully processed. Thank you for choosing us for your next car!

            Reservation Details:
            Car Name: {car_name}
            Reservation ID: {razorpay_payment_id}
            Reserved Amount: ₹{amount_inr}

            Please note that this reservation secures the car for you, and the remaining payment will be due at the time of final purchase. Our team will reach out to guide you through the next steps and ensure a smooth process.

            If you have any questions or require further assistance, feel free to contact our customer support team at any time. We are here to help!

            Thank you for trusting us. We look forward to delivering an exceptional experience with your new car.

            Best regards,
            Veluxe Drive
            """)

            send_mail(subject_buyer, message_buyer, settings.DEFAULT_FROM_EMAIL, [buyer_email])

            return JsonResponse({"status": "success"})
        else:
            return JsonResponse({"status": "failed", "message": "Invalid signature"}, status=400)

    return JsonResponse({"status": "failed", "message": "Invalid request"}, status=400)


def car_search(request):
    query = request.GET.get("q")
    cars = Car.objects.all()

    if query:
        cars = cars.filter(name__icontains=query)  # case-insensitive search

    return render(request, "navbar/collection.html", {"cars": cars})