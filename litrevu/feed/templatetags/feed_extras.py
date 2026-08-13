from django.template import Library

from feed.models import Review

register = Library()


@register.filter
def model_type(instance):
    return type(instance).__name__


@register.filter
def has_review_from(ticket, user):
    return Review.objects.filter(
        ticket=ticket,
        user=user,
    ).exists()


@register.simple_tag(takes_context=True)
def display_poster(context, user):
    if user == context['user']:
        return 'Vous'
    return user.username


@register.filter
def stars(rating):
    return rating * "★" + (5 - rating) * "☆"
