from django.db import models

class Car(models.Model):
    CATEGORY_CHOICES = [
        ("Lamborghini", "Lamborghini"),
        ("Ferrari", "Ferrari"),
        ("McLaren", "McLaren"),
        ("Rolls Royce", "Rolls Royce"),
        ("BMW", "BMW"),
        ("Track Cars", "Track Cars"),

    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to="cars/")
    description = models.TextField()

     # Car Details
    reg_year = models.PositiveIntegerField(blank=True, null=True)  # e.g., 2022
    price = models.BigIntegerField(blank=True, null=True)          # e.g., 1050000000
    kilometers_driven = models.PositiveIntegerField(blank=True, null=True)  # e.g., 2500
    fuel_type = models.CharField(max_length=50, default="Petrol")  # Petrol, Diesel, Electric
    registration_state = models.CharField(max_length=100, blank=True, null=True)  # e.g., Maharashtra

     # 👇 Add this
    is_booked = models.BooleanField(default=False)
    is_sold = models.BooleanField(default=False)  


    # Car Summary
    manufacturing_year = models.PositiveIntegerField(blank=True, null=True)
    vehicle_type = models.CharField(max_length=100, blank=True, null=True)
    engine = models.CharField(max_length=200, blank=True, null=True)
    transmission = models.CharField(max_length=100, blank=True, null=True)
    ownership = models.CharField(max_length=50, blank=True, null=True)
    exterior_color = models.CharField(max_length=100, blank=True, null=True)
    peak_torque = models.CharField(max_length=100, blank=True, null=True)
    peak_power = models.CharField(max_length=100, blank=True, null=True)
    doors = models.PositiveIntegerField(blank=True, null=True)
    drive = models.CharField(max_length=50, blank=True, null=True)
    seating_capacity = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.category})"


class CarImage(models.Model):
    car = models.ForeignKey(Car, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="cars/gallery/")

    def __str__(self):
        return f"Image of {self.car.name}"


class CarSpecification(models.Model):
    SPEC_CATEGORIES = [
        ("Overview", "Overview"),
        ("Engine & Transmission", "Engine & Transmission"),
        ("Hybrid System", "Hybrid System"),
        ("Performance & Efficiency", "Performance & Efficiency"),
        ("Dimensions, Weight, Storage, Capacity", "Dimensions, Weight, Storage, Capacity"),
        ("Warranty & Service Package", "Warranty & Service Package"),
    ]

    car = models.ForeignKey(Car, related_name="specifications", on_delete=models.CASCADE)
    category = models.CharField(max_length=100, choices=SPEC_CATEGORIES)
    label = models.CharField(max_length=100)   # e.g. "Body Type"
    value = models.CharField(max_length=200)   # e.g. "SUV"

    def __str__(self):
        return f"{self.category}: {self.label} ({self.car.name})"

# Top Banner Image
class ContactBanner(models.Model):
    image = models.ImageField(upload_to="contact/banner/")
    
    def __str__(self):
        return f"Contact Banner {self.id}"

# Contact Info with icons (phone, email etc.)
class ContactInfo(models.Model):
    icon = models.ImageField(upload_to="contact/icons/")  # icon image
    title = models.CharField(max_length=100)  # e.g. "Phone", "Email"
    value = models.CharField(max_length=200)  # e.g. +91 9999 9999
    order = models.PositiveIntegerField(default=0)  # for ordering
    
    def __str__(self):
        return self.title

# Showroom Stats (left card details)
class ShowroomStat(models.Model):
    number = models.CharField(max_length=50)   # e.g. "2009", "10000+"
    caption = models.CharField(max_length=200) # e.g. "30 Luxury Cars"
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.number} - {self.caption}"

# Showroom Locations (right side details)
class ShowroomLocation(models.Model):
    city = models.CharField(max_length=100)
    address = models.TextField()
    map_link = models.URLField(blank=True, null=True)
    icon = models.ImageField(upload_to="showroom/icons/", blank=True, null=True)  # <-- NEW


    def __str__(self):
        return self.city


class ExclusiveOfferCategory(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class ExclusiveOffer(models.Model):
    category = models.ForeignKey(ExclusiveOfferCategory, on_delete=models.CASCADE, related_name="offers")
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to="offers/", blank=True, null=True)
    highlight = models.BooleanField(default=False)  # for “Limited-Time Deal” etc.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# Sell car --------------------------

# Banner Section
class AboutBanner(models.Model):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to="about/banner/")

    def __str__(self):
        return self.title


# How It Works Section
class HowItWorks(models.Model):
    logo = models.ImageField(upload_to="about/how_it_works/")
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


# Presence Section
class Presence(models.Model):
    image = models.ImageField(upload_to="about/presence/")

    def __str__(self):
        return "Presence Section"


# Benefits Section (Logos + description on left)
class Benefit(models.Model):
    logo = models.ImageField(upload_to="about/benefits/")
    description = models.TextField()

    def __str__(self):
        return self.description[:50]


# Luxury Cars Section (small images of cars)
class LuxuryCar(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="about/luxury_cars/")

    def __str__(self):
        return self.name


# FAQ Section (Accordion)
class FAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = models.TextField()

    def __str__(self):
        return self.question


# Share Details Form (Not saved in DB, only email)
class ShareDetails(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    variant = models.CharField(max_length=100)
    image1 = models.ImageField(upload_to="about/share_details/", blank=True, null=True)
    image2 = models.ImageField(upload_to="about/share_details/", blank=True, null=True)
    image3 = models.ImageField(upload_to="about/share_details/", blank=True, null=True)
    message = models.TextField()

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.brand}"
    

# service page

# ----------------- Banner Section -----------------
class ServiceBanner(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    background_image = models.ImageField(upload_to="services/banner/", blank=True, null=True)

    def __str__(self):
        return self.title


# ----------------- Small Feature Section -----------------
class ServiceFeature(models.Model):
    icon = models.ImageField(upload_to="services/features/")
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title


# ----------------- Why We Exist Section -----------------
class WhyWeExist(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


class WhyWeExistItem(models.Model):
    parent = models.ForeignKey(WhyWeExist, related_name="items", on_delete=models.CASCADE)
    icon = models.ImageField(upload_to="services/why/")
    title = models.CharField(max_length=150)
    description = models.TextField()

    def __str__(self):
        return self.title


# ----------------- How It Works Section -----------------
class HowItWorksStep(models.Model):
    step_number = models.PositiveIntegerField()
    icon = models.ImageField(upload_to="services/how/")
    title = models.CharField(max_length=150)
    description = models.TextField()

    class Meta:
        ordering = ["step_number"]

    def __str__(self):
        return f"Step {self.step_number}: {self.title}"


# ----------------- Workshop Gallery -----------------
class WorkshopGallery(models.Model):
    description = models.TextField()

    def __str__(self):
        return "Workshop Gallery"


class WorkshopImage(models.Model):
    gallery = models.ForeignKey(WorkshopGallery, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="services/gallery/")

    def __str__(self):
        return f"Image for {self.gallery}"


# ----------------- One Stop Shop -----------------
class OneStopShop(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="services/onestop/")

    def __str__(self):
        return self.title


class OneStopShopLogo(models.Model):
    parent = models.ForeignKey(OneStopShop, related_name="logos", on_delete=models.CASCADE)
    logo = models.ImageField(upload_to="services/onestop/logos/")

    def __str__(self):
        return f"Logo for {self.parent.title}"

