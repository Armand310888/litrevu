from django.urls import path

from . import views


app_name = 'feed'

urlpatterns = [
    path('feed/', views.feed, name='feed'),
    path('tickets/new/', views.ticket_new, name='ticket-new'),
    path('tickets/<int:id>/update/', views.ticket_update, name='ticket-update'),
    path('tickets/<int:id>/review/new/', views.review_from_ticket, name='review-from-ticket'),
    path('ticket/<int:id>/delete/', views.post_delete, {'post_type': 'ticket'}, name='ticket-delete'),
    path('posts/', views.posts, name='posts'),
    path('review/new/', views.review_new, name='review-new'),
    path('review/<int:id>/update/', views.review_update, name='review-update'),
    path('review/<int:id>/delete/', views.post_delete, {'post_type': 'review'}, name='review-delete'),
    path('subscriptions/', views.follow_user, name='subscriptions'),
    path('subscriptions/<int:id>/unsubscribe', views.unfollow_user, name='unsubscribe-user'),
]
