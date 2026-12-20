# django-imagekit creates smaller copies of uploaded images,
# so pages don't have to download the full-size originals.
from django.db import models
from wagtail.models import Page

# TODO: Create a Site Setting Model for the Company

# Home Page
class HomePage(Page):
    """ Home Page Model """
    # TODO: Add some fields for the Homepage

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