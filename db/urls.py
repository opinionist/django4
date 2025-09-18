from django.urls import path, include
from .views import AuthorViewSet, BookViewSet,FirstBookViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'books', BookViewSet)
router.register(r'authors', AuthorViewSet)
router.register(r'recently', FirstBookViewSet, basename='recentbook')

urlpatterns = [
    path("", include(router.urls))
]
