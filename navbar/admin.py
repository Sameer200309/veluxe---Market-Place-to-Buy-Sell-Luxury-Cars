from django.contrib import admin
from .models import Car,ExclusiveOffer, ExclusiveOfferCategory, ContactBanner, ContactInfo, ShowroomStat, ShowroomLocation,AboutBanner, HowItWorks, Presence, Benefit, LuxuryCar, FAQ, ShareDetails
from .models import (
    ServiceBanner, ServiceFeature, WhyWeExist, WhyWeExistItem,
    HowItWorksStep, WorkshopGallery, WorkshopImage,
    OneStopShop, OneStopShopLogo
)
from .models import Car, CarImage, CarSpecification


class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1

class CarSpecificationInline(admin.TabularInline):
    model = CarSpecification
    extra = 1

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "reg_year", "price", "fuel_type")
    inlines = [CarImageInline, CarSpecificationInline]

@admin.register(ContactBanner)
class ContactBannerAdmin(admin.ModelAdmin):
    list_display = ("id", "image")

@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ("title", "value", "order")
    ordering = ("order",)

@admin.register(ShowroomStat)
class ShowroomStatAdmin(admin.ModelAdmin):
    list_display = ("number", "caption", "order")
    ordering = ("order",)

@admin.register(ShowroomLocation)
class ShowroomLocationAdmin(admin.ModelAdmin):
    list_display = ("city", "address", "map_link")

class ExclusiveOfferInline(admin.TabularInline):
    model = ExclusiveOffer
    extra = 1

@admin.register(ExclusiveOfferCategory)
class ExclusiveOfferCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    inlines = [ExclusiveOfferInline]

@admin.register(ExclusiveOffer)
class ExclusiveOfferAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "highlight", "created_at")
    list_filter = ("category", "highlight")
    search_fields = ("title", "description")


# service page
class WhyWeExistItemInline(admin.TabularInline):
    model = WhyWeExistItem
    extra = 1

class WorkshopImageInline(admin.TabularInline):
    model = WorkshopImage
    extra = 1

class OneStopShopLogoInline(admin.TabularInline):
    model = OneStopShopLogo
    extra = 1


@admin.register(ServiceBanner)
class ServiceBannerAdmin(admin.ModelAdmin):
    list_display = ("title",)


@admin.register(ServiceFeature)
class ServiceFeatureAdmin(admin.ModelAdmin):
    list_display = ("title",)


@admin.register(WhyWeExist)
class WhyWeExistAdmin(admin.ModelAdmin):
    inlines = [WhyWeExistItemInline]
    list_display = ("title",)


@admin.register(HowItWorksStep)
class HowItWorksStepAdmin(admin.ModelAdmin):
    list_display = ("step_number", "title")


@admin.register(WorkshopGallery)
class WorkshopGalleryAdmin(admin.ModelAdmin):
    inlines = [WorkshopImageInline]


@admin.register(OneStopShop)
class OneStopShopAdmin(admin.ModelAdmin):
    inlines = [OneStopShopLogoInline]
    list_display = ("title",)

# sell car
admin.site.register(AboutBanner)
admin.site.register(HowItWorks)
admin.site.register(Presence)
admin.site.register(Benefit)
admin.site.register(LuxuryCar)
admin.site.register(FAQ)
admin.site.register(ShareDetails)