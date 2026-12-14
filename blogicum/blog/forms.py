import json

from django import forms
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.utils.safestring import mark_safe

from .models import Comment, Post

User = get_user_model()

# Браузер запоминает часовой пояс пользователя в cookie
# и для нового поста ставит его местное время.
LOCAL_TIME_SCRIPT = '''<script>
(function () {
  var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
  document.cookie = 'timezone=' + tz + ';path=/;max-age=31536000;samesite=lax';
  var field = document.getElementById(%s);
  if (field && field.dataset.autonow) {
    var d = new Date();
    d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
    field.value = d.toISOString().slice(0, 16);
  }
})();
</script>'''


class LocalDateTimeInput(forms.DateTimeInput):
    """Календарь с датой и временем + скрипт местного времени."""

    input_type = 'datetime-local'

    def __init__(self, attrs=None):
        super().__init__(attrs, format='%Y-%m-%dT%H:%M')

    def render(self, name, value, attrs=None, renderer=None):
        html = super().render(name, value, attrs, renderer)
        field_id = json.dumps((attrs or {}).get('id', 'id_' + name))
        return mark_safe(html + LOCAL_TIME_SCRIPT % field_id)


class PostForm(forms.ModelForm):

    class Meta:
        model = Post
        exclude = ('author', 'is_published', 'created_at')
        widgets = {'pub_date': LocalDateTimeInput()}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Новый пост: дата и время подставляются текущие.
        if not self.instance.pk:
            self.fields['pub_date'].initial = timezone.now
            if not self.is_bound:
                self.fields['pub_date'].widget.attrs['data-autonow'] = '1'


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
