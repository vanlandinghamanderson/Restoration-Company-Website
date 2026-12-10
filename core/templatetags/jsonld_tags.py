import json
from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.simple_tag
def jsonld(data):
    if not data:
        return ""
    payload = json.dumps(data).replace("<", "\\u003c")
    return mark_safe(f'<script type="application/ld+json">{payload}</script>')