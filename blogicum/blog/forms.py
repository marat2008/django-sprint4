from django import forms
from django.contrib.auth import get_user_model
from django.utils import timezone

from .models import Comment, Post

User = get_user_model()


class PostForm(forms.ModelForm):

    class Meta:
        model = Post
        exclude = ('author', 'is_published', 'created_at')
        widgets = {
            # Календарь с выбором даты и времени.
            'pub_date': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'},
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Новый пост: дата и время подставляются текущие.
        if not self.instance.pk:
            self.fields['pub_date'].initial = timezone.now


# Форма комментария.
class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ('text',)


# Редактирование профиля.
class UserEditForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email')
