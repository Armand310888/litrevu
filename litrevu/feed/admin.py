from django.contrib import admin

from feed.models import Review, UserFollows, Ticket

# Register your models here.
admin.site.register(Review)
admin.site.register(UserFollows)
admin.site.register(Ticket)