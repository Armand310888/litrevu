from django.template import Library

register = Library()


@register.filter
def model_type(instance):
    return type(instance).__name__


@register.simple_tag(takes_context=True)
def display_poster(context, user):
    if user == context['user']:
        return 'Vous'
    return user.username
