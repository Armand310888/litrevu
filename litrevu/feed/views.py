from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from itertools import chain
from django.db.models import Q

from feed.forms import TicketForm, ReviewForm, FollowUserForm
from feed.models import Ticket, Review, UserFollows

# Create your views here.


@login_required
def feed(request):
    current_user = request.user

    # Récupère les identifiants des utilisateurs suivis
    following = UserFollows.objects.filter(user=current_user)
    followed_users = following.values_list('followed_user', flat=True)

    # Récupère les tickets et reviews pertinentes pour le flux
    feed_tickets = Ticket.objects.filter(
        Q(user__in=followed_users)
        | Q(user=current_user)
    )
    feed_reviews = Review.objects.filter(
        Q(user__in=followed_users)
        | Q(user=current_user)
        | Q(ticket__user=current_user)
    )

    # Fusionne les tickets et reviews et les trie par ordre antéchronologique
    feed_posts = sorted(
        chain(
            feed_tickets,
            feed_reviews,
        ),
        key=lambda post: post.time_created,
        reverse=True,
    )

    paginator = Paginator(feed_posts, 6)
    page = request.GET.get('page')

    page_obj = paginator.get_page(page)

    return render(
        request,
        'feed/feed.html',
        {'page_obj': page_obj}
    )


@login_required
def ticket_new(request):
    ticket_form = TicketForm()

    if request.method == 'POST':
        ticket_form = TicketForm(
            request.POST,
            request.FILES,
        )

        if ticket_form.is_valid():
            ticket = ticket_form.save(commit=False)
            ticket.user = request.user
            ticket.save()

            return redirect('feed:posts')

    return render(
        request,
        'feed/ticket.html',
        {'ticket_form': ticket_form}
    )


@login_required
def ticket_update(request, id):
    ticket = get_object_or_404(
        Ticket,
        id=id,
        user=request.user,
    )
    ticket_form = TicketForm(instance=ticket)

    if request.method == 'POST':
        ticket_form = TicketForm(
            request.POST,
            request.FILES,
            instance=ticket
        )
        if ticket_form.is_valid():
            ticket_form.save()

            return redirect('feed:posts')

    return render(
        request,
        'feed/ticket.html',
        {
            'ticket_form': ticket_form,
            'ticket': ticket,
        }
    )


@login_required
def review_new(request):
    ticket_form = TicketForm()
    review_form = ReviewForm()

    if request.method == 'POST':
        ticket_form = TicketForm(
            request.POST,
            request.FILES
        )
        review_form = ReviewForm(
            request.POST
        )

        if all([ticket_form.is_valid(), review_form.is_valid()]):
            ticket = ticket_form.save(commit=False)
            ticket.user = request.user
            ticket.save()

            review = review_form.save(commit=False)
            review.user = request.user
            review.ticket = ticket
            review.save()

            return redirect('feed:posts')

    return render(
        request,
        'feed/review.html',
        {
            'ticket_form': ticket_form,
            'review_form': review_form,
        }
    )


@login_required
def review_from_ticket(request, id):
    ticket = get_object_or_404(
        Ticket,
        id=id,
    )

    if Review.objects.filter(
        user=request.user,
        ticket=ticket
    ).exists():
        messages.error(
            request,
            "Vous avez déjà publié une critique pour ce ticket."
        )
        return redirect('feed:feed')

    review_form = ReviewForm()

    if request.method == 'POST':
        review_form = ReviewForm(request.POST)

        if review_form.is_valid():
            review = review_form.save(commit=False)
            review.user = request.user
            review.ticket = ticket
            review.save()

            return redirect('feed:posts')

    return render(
        request,
        'feed/review.html',
        {
            'review_form': review_form,
            'ticket': ticket,
        }
    )


@login_required
def review_update(request, id):
    review = get_object_or_404(
        Review,
        id=id,
        user=request.user
    )

    review_form = ReviewForm(instance=review)

    if request.method == 'POST':
        review_form = ReviewForm(
            request.POST,
            instance=review
        )

        if review_form.is_valid():
            review_form.save()

            return redirect('feed:posts')

    return render(
        request,
        'feed/review.html',
        {
            'review_form': review_form,
            'review': review,
            'ticket': review.ticket,
        }
    )


@login_required
def post_delete(request, post_type, id):
    if post_type == 'ticket':
        model = Ticket

    elif post_type == 'review':
        model = Review

    post = get_object_or_404(
        model,
        id=id,
        user=request.user,
    )

    if post_type == 'ticket':
        model_title = post.title

    elif post_type == 'review':
        model_title = post.headline

    if request.method == 'POST':
        post.delete()

        return redirect('feed:posts')

    return render(
        request,
        'feed/delete.html',
        {
            'object': post,
            'model_title': model_title,
        }
    )


@login_required
def posts(request):
    user_tickets = Ticket.objects.filter(user=request.user)

    user_reviews = Review.objects.filter(user=request.user)

    user_posts = sorted(
        chain(user_tickets, user_reviews),
        key=lambda post: post.time_created,
        reverse=True,
    )

    paginator = Paginator(user_posts, 6)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)

    return render(
        request,
        'feed/posts.html',
        {'page_obj': page_obj}
    )


@login_required
def follow_user(request):
    current_user = request.user
    following = UserFollows.objects.filter(user=current_user)
    followers = UserFollows.objects.filter(followed_user=current_user)

    form = FollowUserForm(current_user=current_user)

    if request.method == 'POST':
        form = FollowUserForm(
            request.POST,
            current_user=current_user,
        )

        if form.is_valid():
            followed_user = form.cleaned_data["username"]

            UserFollows.objects.create(
                user=request.user,
                followed_user=followed_user,
            )

            messages.success(
                request,
                f"Vous êtes maintenant abonné à {followed_user.username}"
            )

            return redirect('feed:subscriptions')

    return render(
        request,
        "feed/subscriptions.html",
        {
            'form': form,
            'followers': followers,
            'following': following,
        },
    )


@login_required
def unfollow_user(request, id):
    user_follow = get_object_or_404(
        UserFollows,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        user_follow.delete()

        return redirect('feed:subscriptions')

    return render(
        request,
        'feed/delete.html',
        {'user_follow': user_follow}
    )
