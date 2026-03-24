from django.db.models import SET_NULL
from django.utils.text import slugify
from django.contrib.auth.models import User
from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=20)
    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(blank=True , null=True , unique=True , max_length=80)
    context = models.CharField()
    tags = models.ManyToManyField(Tag , blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User , on_delete=SET_NULL , null=True)

    def save(self , *args , **kwargs):
        base_slug = slugify(self.title)
        slug = base_slug
        count = 1

        while Article.objects.exclude(id = self.id).filter(slug=slug).exists():
            slug = f'{slug}-{count}'
            count += 1
        self.slug = slug
        super().save(*args , **kwargs)

    def __str__(self):
        return f'{self.title}'


































