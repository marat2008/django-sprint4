from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from core.constants import ADMIN_PER_PAGE
from .models import Category, Comment, Location, Post, User


# Массовые действия: отмечаешь галочками записи и выбираешь действие.
@admin.action(description='Опубликовать выбранные')
def make_published(modeladmin, request, queryset):
    queryset.update(is_published=True)


@admin.action(description='Снять с публикации выбранные')
def make_unpublished(modeladmin, request, queryset):
    queryset.update(is_published=False)


# Заменяем стандартную админку пользователя своей.
admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('id', 'username', 'email', 'first_name',
                    'last_name', 'posts_count')
    search_fields = ('username', 'email')
    list_filter = ('username', 'email')
    list_display_links = ('username', 'id')
    list_per_page = ADMIN_PER_PAGE
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name')})
    )

    @admin.display(description='Постов у пользователя')
    def posts_count(self, obj):
        return obj.posts.count()


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    search_fields = ('text', )
    list_display = ('id', 'title', 'author', 'text', 'category',
                    'pub_date', 'location', 'is_published', 'created_at')
    list_display_links = ('title',)
    list_editable = ('category', 'is_published', 'location')
    list_filter = ('created_at', )
    list_per_page = ADMIN_PER_PAGE  # пагинация
    actions = (make_published, make_unpublished)
    empty_value_display = '-пусто-'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('title', )
    list_display = ('pk', 'title', 'description', 'slug',
                    'is_published', 'created_at')
    list_editable = ('slug', 'is_published')
    list_filter = ('created_at', )
    list_per_page = ADMIN_PER_PAGE
    actions = (make_published, make_unpublished)
    empty_value_display = '-пусто-'


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    search_fields = ('name', )
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published', )
    list_filter = ('created_at', )
    list_per_page = ADMIN_PER_PAGE
    actions = (make_published, make_unpublished)
    empty_value_display = '-пусто-'


# Группы не нужны — убираем из админки.
admin.site.unregister(Group)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'post', 'author', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('text',)
    list_per_page = ADMIN_PER_PAGE
