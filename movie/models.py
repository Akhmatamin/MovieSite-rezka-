from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MaxValueValidator,MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.serializers import raise_errors_on_nested_writes

status_choices = (
        ('VIP', 'VIP'),
        ('simple', 'simple'),
    )


class Profile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(12), MaxValueValidator(120)],
                                           null=True,blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    status = models.CharField(choices=status_choices,default='simple',)
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name},{self.last_name}"

class Country(models.Model):
    country_name = models.CharField(max_length=100,unique=True)

    def __str__(self):
        return self.country_name

class Director(models.Model):
    director_name = models.CharField(max_length=100)
    director_biography = models.TextField(null=True, blank=True)
    director_age = models.PositiveSmallIntegerField(null=True, blank=True)
    director_image = models.ImageField(upload_to='director_image',null=True, blank=True)

    def __str__(self):
        return self.director_name

class Actor(models.Model):
    actor_name = models.CharField(max_length=100)
    actor_biography = models.TextField(null=True, blank=True)
    actor_age = models.PositiveSmallIntegerField(null=True, blank=True)
    actor_image = models.ImageField(upload_to='actor_image/',null=True, blank=True)

    def __str__(self):
        return self.actor_name

class Genre(models.Model):
    genre_name = models.CharField(max_length=28,unique=True)

    def __str__(self):
        return self.genre_name

class Movie(models.Model):
    movie_name = models.CharField(max_length=100)
    year = models.DateField()
    country = models.ForeignKey(Country, on_delete=models.CASCADE,related_name='movie_country')
    director = models.ForeignKey(Director, on_delete=models.CASCADE,related_name='director_movies')
    actor = models.ManyToManyField(Actor,related_name='movie_actor')
    genre = models.ManyToManyField(Genre,related_name='movie_genre')
    quality_choices = (
        ('144', '144'),
        ('360', '360'),
        ('480', '480'),
        ('720', '720'),
        ('1080', '1080'),
    )
    quality = models.CharField(choices=quality_choices,default='720')
    movie_time = models.PositiveIntegerField()
    description = models.TextField()
    movie_trailer = models.FileField(upload_to='movie_trailer')
    movie_image = models.ImageField(upload_to='movie_image')
    status_of_movie = models.CharField(choices=status_choices,default='simple')

    def get_avg_rating(self):
        rating = self.review.all()
        if rating.exists():
            return round(sum(i.stars for i in rating) / rating.count(),1)
        return 0

    def __str__(self):
        return self.movie_name

class MovieLanguage(models.Model):
    language = models.CharField(max_length=100)
    video = models.FileField(upload_to='movie_languages')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE,related_name='language_movie')

    def __str__(self):
        return self.language

class Moments(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE,related_name='movie_moments')
    movie_moments = models.ImageField(upload_to='movie_moments/')

    def __str__(self):
        return str(self.movie_moments)

class Rating(models.Model):
    user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE,related_name='review')
    stars = models.PositiveSmallIntegerField(choices=[(i,str(i)) for i in range(1,11)],
                                             null=True,blank=True)
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.stars

class Favorite(models.Model):
    user = models.OneToOneField(Profile, on_delete=models.CASCADE,related_name='user_favorite')

    def __str__(self):
        return self.user

class FavoriteMovie(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE,related_name='movie_favorite')

    def __str__(self):
        return self.favorite

class History(models.Model):
    user = models.ForeignKey(Profile, on_delete=models.CASCADE,related_name='user_history')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE,related_name='movie_history')
    viewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user},{self.movie}"

