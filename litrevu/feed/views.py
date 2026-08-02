from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from feed.forms import TicketForm, ReviewForm
from feed.models import Ticket

# Create your views here.


@login_required
def feed(request):
    return render(request, 'feed/feed.html')


@login_required
def ticket_new(request):
    form = TicketForm()

    if request.method == 'POST':
        form = TicketForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()

            return redirect(settings.LOGIN_REDIRECT_URL)

    return render(
        request,
        'feed/ticket_new.html',
        {'form': form}
    )


@login_required
def ticket_update(request, id):
    ticket = get_object_or_404(
        Ticket,
        id=id,
        user=request.user,
    )
    form = TicketForm(instance=ticket)

    if request.method == 'POST':
        form = TicketForm(
            request.POST,
            request.FILES,
            instance=ticket
        )
        if form.is_valid():
            form.save()

            return redirect(settings.LOGIN_REDIRECT_URL)

    return render(
        request,
        'feed/ticket_update.html',
        {
            'form': form,
            'ticket': ticket,
        }
    )


@login_required
def review_from_ticket(request, id):
    ticket = get_object_or_404(
        Ticket,
        id=id,
    )

    form = ReviewForm()

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.ticket = ticket
            review.save()

            return redirect(settings.LOGIN_REDIRECT_URL)

    return render(
        request,
        'feed/review_new.html',
        {
            'form': form,
            'ticket': ticket,
        }
    )


@login_required
def posts(request):
    user_tickets = Ticket.objects.filter(
        user=request.user).order_by('-time_created')

    return render(
        request,
        'feed/posts.html',
        {'user_tickets': user_tickets}
    )
