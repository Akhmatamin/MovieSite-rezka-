from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin


class MovieLanguageInline(admin.TabularInline):
    model = MovieLanguage
    extra = 1

class MomentsInline(admin.TabularInline):
    model = Moments
    extra = 2


@admin.register(Movie)
class MovieAdmin(TranslationAdmin):
    inlines = [MovieLanguageInline, MomentsInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Genre)
class GenreAdmin(TranslationAdmin):
    pass

admin.site.register(Profile)
admin.site.register(Country)
admin.site.register(Director)
admin.site.register(Actor)
admin.site.register(MovieLanguage)
admin.site.register(Moments)
admin.site.register(FavoriteMovie)
admin.site.register(Rating)
admin.site.register(Favorite)
admin.site.register(History)



