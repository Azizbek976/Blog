from http.cookiejar import LWPCookieJar

from django.contrib import admin
from django.urls import path

from main.views import HomeView, RegisterView, LoginView, logout_view, EditView, ArticleDetailsView, DeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view() , name='home'),
    path('register/' , RegisterView.as_view() , name='register') ,
    path('login/' , LoginView.as_view() , name='login') ,
    path('logout/' , logout_view , name='logout') ,
    path('edit/<int:pk>/' , EditView.as_view() , name='edit') ,
    path('article-details/<slug:slug>/' , ArticleDetailsView.as_view() , name='article-details') ,
    path('article/delete/<int:pk>/' , DeleteView.as_view() , name='delete')







]
