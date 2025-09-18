from rest_framework import viewsets
from rest_framework.pagination import LimitOffsetPagination
from .serializers import BookSerializer, AuthorSerializer
from .models import Book, Author

# Create your views here.
class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all().order_by('-id')
    serializer_class = AuthorSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
        
class FirstBookViewSet(viewsets.ModelViewSet):
    serializer_class = BookSerializer
    pagination_class = LimitOffsetPagination
    def get_queryset(self):
        return Book.objects.exclude(author__name__istartswith='최').order_by('-id')
