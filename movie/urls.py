from django.urls import path,include
from .views import *
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'profile', ProfileViewSet, basename='profile')
router.register(r'movie-language', MovieLanguageViewSet, basename='movie-languages')
router.register(r'moment',MomentsViewSet, basename='moments')
router.register(r'rating', RatingViewSet, basename='ratings')
router.register(r'favorite', FavoriteViewSet, basename='favorites')
router.register(r'favorite-movie', FavoriteMovieViewSet, basename='favorite-movies')
router.register(r'history', HistoryViewSet, basename='history')

urlpatterns = [
    path('', include(router.urls)),
    path('movie/',MovieListAPIView.as_view(),name='movie-list'),
    path('movie/<int:pk>/',MovieDetailAPIView.as_view(),name='movie-detail'),
    path('director/',DirectorListAPIView.as_view(),name='director-list'),
    path('director/<int:pk>/',DirectorDetailAPIView.as_view(),name='director-detail'),
    path('actor/',ActorListAPIView.as_view(),name='actor-list'),
    path('actor/<int:pk>/',ActorDetailAPIView.as_view(),name='actor-detail'),
    path('country/',CountryListAPIView.as_view(),name='country-list'),
    path('country/<int:pk>/',CountryDetailAPIView.as_view(),name='country-detail'),
    path('genre/',GenreListAPIView.as_view(),name='genre-list'),
    path('genre/<int:pk>/',GenreDetailAPIView.as_view(),name='genre-detail'),
]
