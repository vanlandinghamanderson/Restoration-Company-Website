import re
from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter(name="highlight")
def highlight_span(value):
    if not value:
        return ""
    escaped = escape(value)

    #Matches *word* or *multiple word*
    formatted = re.sub(r"\*(.+?)\*", r'<span class="hero__content-highlight">\1</span>', escaped)
    return mark_safe(formatted)