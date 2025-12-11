from rest_framework import serializers
from .models import *

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['username']

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name']



class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']



class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']

class MovieListSerializer(serializers.ModelSerializer):
    country = CountryListSerializer(read_only=True)
    genre = GenreListSerializer(many=True,read_only=True)
    avg_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id','movie_name','movie_image','year','avg_rating','genre','country','status_of_movie']

    def get_avg_rating(self,obj):
        return obj.get_avg_rating()

class DirectorDetailSerializer(serializers.ModelSerializer):
    director_movies = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = Director
        fields = ['director_name','director_image','director_movies']

class CountryDetailSerializer(serializers.ModelSerializer):
    movie_country = MovieListSerializer(many=True,read_only=True)
    class Meta:
        model = Country
        fields = ['country_name','movie_country']

class ActorDetailSerializer(serializers.ModelSerializer):
    movie_actor = MovieListSerializer(many=True,read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_name','actor_image','movie_actor']

class GenreDetailSerializer(serializers.ModelSerializer):
    movie_genre = MovieListSerializer(many=True,read_only=True)
    class Meta:
        model = Genre
        fields = ['genre_name','movie_genre']

class MovieLanguageListSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['language','video']

class MovieLanguageDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = '__all__'

class MomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie_moments']

class RatingSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Rating
        fields = ['user','stars','feedback','created_at']

class MovieDetailSerializer(serializers.ModelSerializer):
    country = CountryListSerializer(read_only=True)
    genre = GenreListSerializer(many=True, read_only=True)
    actor = ActorListSerializer(many=True)
    director = DirectorListSerializer(read_only=True)
    language_movie = MovieLanguageListSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    movie_moments = MomentsSerializer(many=True)
    review = RatingSerializer(many=True)
    class Meta:
        model = Movie
        fields = ['id','movie_name','country','genre','actor','director','avg_rating','year','movie_image',
                  'quality','description','movie_trailer','status_of_movie','language_movie','movie_moments','review']

    def get_avg_rating(self,obj):
        return obj.get_avg_rating()



class FavoriteMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'


class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'
