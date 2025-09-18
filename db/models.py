from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.
class Author(models.Model):
    name = models.TextField(max_length = 100)
    age = models.SmallIntegerField()
    
    class Meta:
        verbose_name = _("작가")
        verbose_name_plural = _("작가들")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("_detail", kwargs={"pk": self.pk})
    
class Book(models.Model):
    name = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    create_at = models.DateTimeField(auto_now=False, auto_now_add=True)
    
    class Meta:
        verbose_name = _("책")
        verbose_name_plural = _("책들")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("_detail", kwargs={"pk": self.pk})
