from django.contrib import admin

from feed.models import Review, UserFollows, Ticket

# Register your models here.
admin.site.register(UserFollows)


class TicketAdmin(admin.ModelAdmin):
    list_display = ('title', 'user')


admin.site.register(Ticket, TicketAdmin)


class ReviewAdmin(admin.ModelAdmin):
    list_display = ('headline', 'ticket', 'user')


admin.site.register(Review, ReviewAdmin)
