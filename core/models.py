# django-imagekit creates smaller copies of uploaded images,
# so pages don't have to download the full-size originals.
from django.db import models
from wagtail.models import Page
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting
from wagtail.admin.panels import FieldPanel, MultiFieldPanel, FieldRowPanel


# TODO: Create a Site Setting Model for the Company
@register_setting
class CompanySiteSetting(BaseSiteSetting):
    name = models.CharField(max_length=200, help_text="Enter Your Company Name")
    logo = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=False,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    phone_number = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    street_address = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=80, blank=True)
    state = models.CharField(max_length=80, blank=True)
    zip_code = models.CharField(max_length=5, blank=True)
    hours = models.TextField(blank=True, help_text="One line per day range, e.g. 'Mon–Fri: 8am–6pm'.")
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    google_business_url = models.URLField(blank=True)
    roofing_website_url = models.URLField(blank=True)

    panels = [
        MultiFieldPanel([
            FieldPanel("name"),
            FieldPanel("logo"),
            FieldRowPanel([
                FieldPanel("email"),
                FieldPanel("phone_number"),
                FieldPanel("hours"),
                FieldPanel("google_business_url"),
            ], heading="Contact Information"),
            MultiFieldPanel([
                FieldPanel("street_address"),
                FieldRowPanel([
                    FieldPanel("city"),
                    FieldPanel("state"),
                    FieldPanel("zip_code"),
                ]),
            ], heading="Social Media Information"),
            MultiFieldPanel([
                FieldPanel("facebook_url"),
                FieldPanel("twitter_url"),
                FieldPanel("instagram_url"),
                FieldPanel("linkedin_url"),
            ], heading="Social Media Information"),
            MultiFieldPanel([
                FieldPanel("roofing_website_url"),
            ], heading="Other Websites"),
        ], heading="Company Information"),
    ]

    class Meta:
        verbose_name = "Company Site Setting"

    @property
    def full_address(self):
        return f"{self.street_address}, {self.city}, {self.state} {self.zip_code}"

    @property
    def telephone(self):
        return "".join(c for c in self.phone_number if c.isdigit() or c == "+")

    @property
    def hours_line(self):
        return [line for line in self.hours.splitlines() if line.split()]
    
# Home Page
class HomePage(Page):
    """ Home Page Model """
    templates = "core/home_page.htm."
    max_count = 1

    hero_title = models.CharField(max_length=255, blank=False, help_text="Wrap a word in ** to hightlight")
    hero_subtitle = models.TextField(blank=True)
    hero_cta = models.ForeignKey(
        "wagtailcore.Page",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    content_panels = Page.content_panels + [
        FieldPanel("hero_title"),
        FieldPanel("hero_subtitle"),
    ]

    class Meta:
        verbose_name = "Home Page"

# TODO: Create a Carousel Model for the Homepage
# TODO: Create a Service List Page Model
# TODO: Create a Service Detail Page Model
# TODO: Create a Blog List Page Model
# TODO: Create a Blog Detail Page Model
# TODO: Create a About Page Model
# TODO: Create a Gallery Page Model
# TODO: Create a Contact Page Model


### SNIPPETS

# Service Area model
class ServiceArea(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=2, default='NC')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'city']
        verbose_name_plural = 'Service Areas'

    def __str__(self):
        return f'{self.city}, {self.state}'

# Review Model
class Review(models.Model):
    rating = models.PositiveSmallIntegerField(default=5)
    quote = models.TextField()
    name = models.CharField(max_length=120)
    service_area = models.ForeignKey(ServiceArea, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        ordering = ['-id']
        verbose_name_plural = 'Reviews'

    def __str__(self):
        return f"{self.name}, ({self.rating}*)"