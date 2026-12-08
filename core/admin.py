from django.contrib import admin
from .models import CarouselBackground, Customer, Post, SiteSetting, Service, Certification, ServiceArea, Review, Team, Project, BusinessHours

# Carousel Background Admin
@admin.register(CarouselBackground)
class CarouselBackgroundAdmin(admin.ModelAdmin):
    fields = ('title', 'description', 'image', 'video', 'order', 'is_active')
    list_display = ('title', 'caption', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'caption')
    ordering = ('order',)

# Business Hours Admin
class BusinessHoursInline(admin.TabularInline):
    model = BusinessHours
    extra = 0
    max_num = 7

# Site Setting Admin
@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Company Information', {'fields': ['company_name', 'email', 'phone_number', 'address', 'city', 'state', 'zip_code']}),
        ('Social Media Information', {'fields': ['instagram_url', 'facebook_url', 'twitter_url', 'linkedin_url', 'google_url']}),
        ('Other Websiters', {'fields': ('roofing_website_url',)}),
        ('SEO', {'fields': ['meta_title', 'meta_description']}),
    )
    inlines = [BusinessHoursInline]


    def has_add_permission(self, request):
        # Allow adding only if there are no existing SiteSetting instances
        return not SiteSetting.objects.exists()


# Restoration Service Admin
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Content', {'fields': ['name', 'slug', 'short_description', 'description', 'image', 'order', 'is_active']}),
        ('SEO', {'fields': ['meta_title', 'meta_description',]}),
    )

# Certification Admin
@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['title', 'alt_text', 'caption', 'description']
    list_editable = ['alt_text', 'caption', 'description']

# Restoration Service Areas Admin
@admin.register(ServiceArea)
class ServiceAreaAdmin(admin.ModelAdmin):
    list_display = ['city', 'state', 'order', 'is_active']
    list_editable = ['order', 'is_active']

# Restoration Review Admin
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['rating', 'name', 'service_area', 'service']
    list_filter = ['service_area', 'service']

# Restoration Team Admin
@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['team_member', 'occupation', 'order']
    list_display_links = ('occupation',)

# Restoration Project Admin
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'service']
    list_filter = ['service']

# Posts Admin
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'is_published', 'published_at']
    list_filter = ['is_published', 'related_service']
    prepopulated_fields = {'slug':('title',)}
    fieldsets = (
        ('Content', {'fields': ['title', 'slug', 'excerpt', 'content', 'author', 'related_service']}),
        ('Publishing', {'fields': ['is_published', 'published_at']}),
        ('SEO', {'fields': ['meta_title', 'meta_description']}),
    )

# Customers Admin
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone_number', 'requested_service', 'created_at']
    list_filter = ['requested_service', 'created_at']
    readonly_fields = ('full_name', 'email', 'phone_number', 'requested_service', 'message', 'created_at')
    