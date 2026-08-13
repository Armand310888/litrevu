from django import forms
from django.contrib.auth import get_user_model

from feed.models import Ticket, Review, UserFollows

User = get_user_model()

USERNAME_MAX_LENGTH = User._meta.get_field("username").max_length


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ('title', 'description', 'image')


class ReviewForm(forms.ModelForm):
    rating = forms.TypedChoiceField(
        label="Evaluation (min : 0 - max : 5)",
        choices=Review.RATING_CHOICES,
        coerce=int,
        widget=forms.RadioSelect,
        required=True,
    )

    class Meta:
        model = Review
        fields = ('headline', 'rating', 'body')


class FollowUserForm(forms.Form):
    username = forms.CharField(
        max_length=USERNAME_MAX_LENGTH,
        label="Nom d'Utilisateur"
    )

    def __init__(self, *args, current_user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.current_user = current_user

    def clean_username(self):
        username = self.cleaned_data["username"]

        try:
            followed_user = User.objects.get(username=username)

        except User.DoesNotExist:
            raise forms.ValidationError(
                "Cet utilisateur n'existe pas."
            )

        if followed_user == self.current_user:
            raise forms.ValidationError(
                "Vous ne pouvez pas vous suivre vous-même."
            )

        if UserFollows.objects.filter(
            user=self.current_user,
            followed_user=followed_user,
        ).exists():
            raise forms.ValidationError(
                "Vous êtes déjà abonné à cet utilisateur."
            )

        return followed_user
