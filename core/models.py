from django.db import models

from modelcluster.fields import ParentalKey

from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField, StreamField
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting
from wagtail.admin.panels import FieldPanel, MultiFieldPanel, FieldRowPanel, InlinePanel
from wagtail.snippets.models import register_snippet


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

# ------------------
# Home Page Carousel
# ------------------
class HomePageCarousel(Orderable):
    """ 4 Different Images for Each Service for the Homepage Carousel """

    page = ParentalKey("core.HomePage", related_name="carousel_images")
    carousel_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    panels = [
        FieldPanel("carousel_image"),
    ]

# ---------
# Home Page
# ---------
class HomePage(Page):
    """ Home Page Model """
    
    templates = "core/home_page.htm."
    max_count = 1
    subpage_types = [
        'core.ServiceListPage',
    ]

    hero_title = models.CharField(max_length=255, blank=False, help_text="Wrap a word in ** to hightlight")
    hero_subtitle = models.TextField(blank=True)
    hero_cta = models.ForeignKey(
        "wagtailcore.Page",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    services_intro = RichTextField(blank=True)
    reasons_intro = RichTextField(blank=True)
    projects_intro = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("hero_title"),
        FieldPanel("hero_subtitle"),
        MultiFieldPanel([
            InlinePanel("carousel_images"),
        ], heading="Carousel Images"),
        FieldPanel("services_intro"),
        FieldPanel("reasons_intro"),
        FieldPanel("projects_intro"),
    ]

    class Meta:
        verbose_name = "Home Page"

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        # TODO: Add the ServiceDetail Page
        # TODO: Add the BlogDetail Page
        # TODO: Add the Project Page
        service_areas = ServiceArea.objects.filter(is_active=True)
        context["service_areas"] = service_areas
        return context

# -----------------
# Service List Page
# -----------------
class ServiceListPage(Page):
    """ Lists all the Service Detail Pages """

    template = "core/service_list_page.html"
    max_count = 1
    subpage_types = [
        'core.ServiceDetailPage',
    ]
    parent_page_types = [
        'core.HomePage',
    ]

    intro = models.TextField(blank=True)
    content_panels = Page.content_panels + [
        FieldPanel("intro"),
    ]

    pass

# -------------------
# Service Detail Page
# -------------------
class ServiceDetailPage(Page):
    pass

# TODO: Create a Blog List Page Model
# TODO: Create a Blog Detail Page Model
# TODO: Create a About Page Model
# TODO: Create a Gallery Page Model
# TODO: Create a Contact Page Model

# ------------------
# Service Area Model
# ------------------
@register_snippet
class ServiceArea(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=80, default='North Carolina')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    panels = [
        MultiFieldPanel([
            FieldRowPanel([
                FieldPanel("city"),
                FieldPanel("state"),
            ], heading="City and State"),
            FieldRowPanel([
                FieldPanel("order"),
                FieldPanel("is_active"),
            ], heading="Other Information")
        ], heading="Service Areas"),
    ]

    class Meta:
        ordering = ['order', 'city']
        verbose_name_plural = 'Service Areas'

    def __str__(self):
        return f'{self.city}, {self.state}'

# ------------
# Review Model 
# ------------
@register_snippet
class Review(models.Model):
    rating = models.PositiveSmallIntegerField(default=5)
    quote = models.TextField()
    name = models.CharField(max_length=120)
    service_area = models.ForeignKey(ServiceArea, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=False)

    panel = [
        MultiFieldPanel([
            FieldPanel("rating"),
            FieldPanel("quote"),
            MultiFieldPanel([
                FieldRowPanel([
                    FieldPanel("name"),
                    FieldPanel("service_area"),
                ])
            ], heading="Created By"),
            MultiFieldPanel([
                FieldRowPanel([
                    FieldPanel("created_at"),
                    FieldPanel("is_active"),
                ], heading="Created")
            ])
        ], heading="Reviews"),
    ]

    class Meta:
        ordering = ['-id']
        verbose_name_plural = 'Reviews'

    def __str__(self):
        return f"{self.name}, ({self.rating}*)"