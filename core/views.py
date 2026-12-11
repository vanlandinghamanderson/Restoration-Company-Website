from django.shortcuts import render, get_object_or_404, redirect
from .models import CarouselBackground, Post, Service, Certification, Review, Team, Project
from .forms import CustomerForm
from django.contrib import messages as message
from django.views.decorators.http import require_POST
from django.http import JsonResponse
# This lets you build more complex database filters, especially with boolean combinations
from django.db.models import Q 



# Home Page
def index(request):
    carousel_background = CarouselBackground.objects.exclude(Q(image='') & Q(video=''))
    reviews = Review.objects.filter(is_active=True)
    certifications = Certification.objects.filter(is_active=True)
    projects = Project.objects.filter(is_published=True)[:3]
    posts = Post.objects.filter(is_published=True)[:3] #Slices 3
    return render(request, 'core/index.html', {
        'carousel_background': carousel_background,
        'reviews': reviews,
        'certifications': certifications,
        'projects': projects,
        'posts': posts,
        'page_title': 'Trusted Restoration Contractor in Eastern, North Carolina', 
        'meta_description': 'StaDry delivers expert water, fire, and mold remediation restoration services in Eastern NC. Free estimates.',
    })

# Gallery Page
def gallery(request):
    service_filter = request.GET.get('service')
    projects = Project.objects.filter(is_published=True)
    services = Service.objects.filter(is_active=True)
    active_service = None
    if service_filter:
        projects = projects.filter(service__slug=service_filter)
        active_service = service_filter
    return render(request, 'core/gallery.html', {
        'projects':projects,
        'services': services,
        'active_service':active_service,
        'breadcrumbs': [('Home', '/'), ('Gallery', None)],
        'page_title': 'Our Project Gallery',
        'meta_description': "See StaDry Restoration Projects From the Past",
    })

# About Us Page
def about(request):
    certifications = Certification.objects.filter(is_active=True)
    teams = Team.objects.filter(is_active=True)
    reviews = Review.objects.filter(is_active=True)
    return render(request, 'core/about.html', {
        'certifications': certifications,
        'teams': teams,
        'reviews': reviews,
        'breadcrumbs': [('Home', '/'), ('About', None)],
        'page_title': 'Meet Our Team',
        'meta_description': 'Wanna Learn? Meet the Team from StaDry',
    })
                  

def _contact_initial(slug):
    """Pre-fill the contact when arriving from a 'Request This Service' """
    if not slug:
        return {}
    service = Service.objects.filter(slug=slug, is_active=True).first()
    if not service:
        return {}
    return {
        'requested_service': service,
        'message': f"I'd like to request {service.name} service."
    }

# Contact Page
# 'if request.method == 'POST' is after a customer writes a message, that's for the submit button, otherwise it's an empty form
# 'form = CustomerForm(request.POST) is for a customer who fills in the form and submits it, the data is sent to the server and stored in the database
# 'if form.is_valid()' is for the server to check if the data is valid, if it is valid, it will be saved in the database
def contact(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            message.success(request, 'Thank you for your message! We will get back to you as soon as possible.')
            return redirect('contact')
    else: 
        form = CustomerForm(initial=_contact_initial(request.GET.get('requested_service')))
    return render(request, 'core/contact.html', {
        'form': form,
        'breadcrumbs': [('Home', '/'), ('Contact', None)],
        'page_title': 'Contact Us Today',
        'meta_description': 'Feel Free to Reach Out to Us for Your Restoration Needs',
    })

# Contact API
# '@required_POST' means only accept submissions (GET gets a 405)
# 'form = CustomerForm(request.POST)' same as contact view
#  If the form is valid, it saves the database prints as 200 ok, otherwise it prints as 400 bad request
@require_POST
def contact_api(request):
    form = CustomerForm(request.POST)
    if form.is_valid():
        form.save()
        return JsonResponse({'ok': True}, status=200)
    return JsonResponse({'ok': False, 'errors': form.errors}, status=400)

# Our Services Page
def service_list(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'core/service_list.html', {
        'services': services,
        'breadcrumbs': [('Home', '/'), ('Services', None)],
        'page_title': 'Our Restoration Services',
        'meta_description': "Explore StaDry's Restoration Services: Mold Remediation, Water Damage, Fire & Smoke Damage, and Other Kinds of Restoration.",
    })

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, is_active=True)

    # Creates the service detail schema
    service_data = {
        "@type": "Service",
        "name": service.name,
        "description": service.description,
        "url": request.build_absolute_uri(),
    }

    # Checks to see if there's an image
    if service.image:
        service_data["image"] = request.build_absolute_uri(service.image.url)
    
    posts = Post.objects.filter(related_service=service, is_published=True)[:3]
    projects = Project.objects.filter(service=service, is_published=True)
    return render(request, 'core/service_detail.html', {
        'service': service,
        'posts': posts,
        'projects': projects,
        'breadcrumbs': [('Home', '/'), ('Services', '/services/'), (service.name, None)],
        'page_title': service.get_meta_title(),
        'meta_description': service.get_meta_description(),
        'service_data': service_data,
    })

# Blog List Page
def blog_list(request):
    service_filter = request.GET.get('service')
    posts = Post.objects.filter(is_published=True).order_by('-created_at')
    services = Service.objects.filter(is_active=True)
    active_service = None
    if service_filter:
        posts = posts.filter(related_service__slug=service_filter)
        active_service = service_filter

    # Define the Blog Lists Data
    blog_list_data = {
        "@type": "CollectionPage",
        "name": "Blog Posts",
        "description": "Collection of blog posts"
    }

    # Adds an ItemList for better search result display
    if posts.exists():
        articles_data = {
            "@type": "ItemList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i+1,
                    "item": {
                        "@type": "BlogPosting",
                        "headline": post.title,
                        "url": request.build_absolute_uri(post.get_absolute_url()),
                        "datePublished": post.created_at.isoformat()
                    }
                } for i, post in enumerate(posts[:10]) #Limits for perfomance
            ]
        }
        structured_data_list = [blog_list_data, articles_data]
    else:
        structured_data_list = [blog_list_data]

    return render(request, 'core/blog_list.html', {
        'posts': posts,
        'services': services,
        'active_service': active_service,
        'breadcrumbs': [('Home', '/'), ('Blogs', None)],
        'page_title': 'Our Blog Posts',
        'structured_data_list': structured_data_list,
        'meta_description': 'Look at our Wonderful Posts from StaDry!'
    })

# Blog Detail Page
def blog_detail(request, slug):
    """
    Render a single blog post page

    Looks up the post by its URL slug and finds a few related posts
    that share the same service
    """

    # Gets the published post matching this slug, otherwise show a 404 page
    post = get_object_or_404(Post, slug=slug, is_published=True)

    # Up to 3 other published posts about the same service
    related_posts = Post.objects.filter(
        is_published=True, related_service=post.related_service
    ).exclude(pk=post.pk)[:3]

    # Create detailed blog post schema
    blog_data = {
        "@type": "BlogPosting",
        'headline': post.title,
        "description": post.excerpt,
        "author": {
            "@type": "Person",
            "name": post.author,
        },
        "datePublished": post.created_at.isoformat(),
        "dateModified": post.updated_at.isoformat(),
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": request.build_absolute_uri(post.get_absolute_url()),
        }
    }

    return render(request, 'core/blog_detail.html', {
        'post': post,
        'related_posts': related_posts,
        'page_title': post.get_meta_title(),
        'meta_description': post.get_meta_description(),
        'breadcrumbs': [('Home', '/'), ('Blogs', '/blogs/'), (post.title, None)],
        'structured_data_list': [blog_data]
    })