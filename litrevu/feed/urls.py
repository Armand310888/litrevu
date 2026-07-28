from django.urls import path

from . import views


app_name = 'feed'

urlpatterns = [
    path('feed/', views.feed, name='feed'),
    path('tickets/new/', views.ticket_new, name='ticket-new'),
]
