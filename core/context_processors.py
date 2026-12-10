from .models import SiteSetting, Service, ServiceArea
# Step 3: Import the settings
from django.conf import settings

def site_globals(request):
    canonical_url = request.build_absolute_uri(request.path) if hasattr(request, 'path') else ''
    site_setting = SiteSetting.objects.prefetch_related('business_hours').first()

    og_image = ""
    if site_setting and site_setting.logo:
        og_image = request.build_absolute_uri(site_setting.logo.url)
        
    services = Service.objects.filter(is_active=True)
    service_areas = ServiceArea.objects.all()
    return {
        'services': services,
        'service_areas': service_areas,
        'site_setting': site_setting,
        'google_maps_api_key': settings.GOOGLE_MAPS_API_KEY,
        'canonical_url': canonical_url,
        'og_image': og_image,
    }

def jsonld_context(request):
    site_setting = SiteSetting.objects.prefetch_related('business_hours').first()
    services = Service.objects.filter(is_active=True)
    service_areas = list(ServiceArea.objects.all())

    # Creates the business schemas
    business_data = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": site_setting.company_name,
        "url": request.build_absolute_uri("/"),
        "telephone": site_setting.phone_number,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": site_setting.address,
            "addressLocality": site_setting.city,
            "addressRegion": site_setting.state,
            "postalCode": site_setting.zip_code,
            "addressCountry": "US",
        },
        "sameAs": [
           site_setting.roofing_website_url,
           site_setting.instagram_url,
           site_setting.facebook_url,
           site_setting.twitter_url,
           site_setting.linkedin_url,
           site_setting.google_url,
        ]
    }

    # Adds the logo if avaliable, if it's in the schema, it catches a bug
    if site_setting.logo:
        business_data["logo"] = request.build_absolute_uri(site_setting.logo)

    # Adds the valid way to list all services
    if services:
        business_data["makesOffer"] = [
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": service.name,
                    "description": service.description,
                },
            }
            for service in services
        ]

    # Adds the valid way to list service areas
    if service_areas:
        business_data["areasServed"] = [
            {
                "@type": "City",
                "name": service_area.city,
                "containedInPlace": {
                    "@type": "State",
                    "name": service_area.state,
                },
            }
            for service_area in service_areas
        ]

    return { 'business_data': business_data, }