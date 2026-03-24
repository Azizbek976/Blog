from django.contrib import admin
# from django.contrib.auth.models import User
# from django.contrib.auth.admin import UserAdmin
from main.models import *


@admin.register(Tag)
class Admintag(admin.ModelAdmin):
    list_display = ('id' , 'name')
    list_display_links = ('id' ,)
    list_editable = ('name' ,)

@admin.register(Article)
class Admin(admin.ModelAdmin):
    list_display = ('id' , 'title' , 'slug' , 'context' , 'display_tags' , 'created_at' , 'author')
    list_display_links = ('id' ,)
    list_editable = ('title' , 'context' , 'author')



    def display_tags(self , obj):
        return ", ".join([tag.name for tag in obj.tags.all()])
    display_tags.short_description = 'Tags'
