from django import template

register = template.Library()


@register.inclusion_tag("partials/post_card.html")
def post_card(post):
    return {"post": post}
