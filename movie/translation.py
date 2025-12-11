from .models import Movie, Genre
from modeltranslation.translator import TranslationOptions,register

@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('movie_name','country','genre','description')

@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name',)


