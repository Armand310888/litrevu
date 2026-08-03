from django import forms

from feed.models import Ticket, Review


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ('title', 'description', 'image')


class ReviewForm(forms.ModelForm):
    rating = forms.TypedChoiceField(
        choices=Review.RATING_CHOICES,
        coerce=int,
        widget=forms.RadioSelect,
        required=True,
    )

    class Meta:
        model = Review
        fields = ('headline', 'rating', 'body')
