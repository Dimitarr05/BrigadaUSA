from django import template

register = template.Library()


@register.filter
def dollars(amount):
    return f"${amount:,.2f}"
