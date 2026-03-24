from django.contrib.auth import authenticate, login , logout
from django.shortcuts import render, redirect, get_object_or_404
from django.template.context_processors import request
from django.views.generic.base import View
from django.contrib.auth.mixins import LoginRequiredMixin
from main.models import *

class HomeView(LoginRequiredMixin , View):
    login_url = 'login'
    def get(self , request):
        if request.user.is_authenticated:
            articles = Article.objects.filter(author=request.user).order_by('-created_at')
            tags = Tag.objects.all()

            context = {'articles': articles,
                       'tags': tags}

            return render(request, 'home.html', context)
        return redirect('register')

    def post(self , request):

        title = request.POST.get('title')
        context = request.POST.get('context')
        tag = request.POST.get('tag')

        article = Article.objects.create(
            title = title ,
            context = context ,
            author = request.user
        )

        if tag:
            tag = Tag.objects.get(id=tag)
            article.tags.add(tag)

        return self.get(request)


class RegisterView(View):
    def get(self , request):
        return render(request , 'register.html')
    def post(self , request):
        if request.POST.get('username') and request.POST.get('password') == request.POST.get('password'):
            user = authenticate(
            username = request.POST.get('username') ,
            password = request.POST.get('password')
        )
        if user is None:
            User.objects.create_user(
                username=request.POST.get('username'),
                password=request.POST.get('password')
            )
            return redirect('login')
        return redirect('register')

class LoginView(View):
    def get(self , request):
        return render(request ,'login.html')
    def post(self , request):
        user = authenticate(
            username = request.POST.get('username') ,
            password = request.POST.get('password')
        )
        if user is not None:
            login(request, user)
            return redirect('home')
        elif not user:
            context = {'error' : 'Foydalanuvchi nomi yoki parol xato! Balki ro\'yxatdan o\'tmagandirsiz ?'}
            return render(request , 'login.html' , context)
        return redirect('register')

def logout_view(request):
    logout(request)
    return redirect('login')


class EditView(LoginRequiredMixin , View):
    def get(self , request , pk):
        article = get_object_or_404(Article , pk=pk , author=request.user)
        context = {'article' : article}
        return render(request , 'edit.html' , context)
    def post(self , request , pk):
        article =get_object_or_404(Article , pk=pk , author=request.user)


        article.title = request.POST.get('title')
        article.context = request.POST.get('context')
        article.save()

        return redirect('home')

class ArticleDetailsView(View):
    def get(self , request , slug):
        article = get_object_or_404(Article , slug=slug , author=request.user)
        context = {'article' : article}
        return render(request , 'article-details.html' , context)

class DeleteView(View):
    def get(self , request , pk):
        article = get_object_or_404(Article , pk=pk , author=request.user)
        article.delete()
        return redirect('home')














