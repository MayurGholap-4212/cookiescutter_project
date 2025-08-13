from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Post
from .forms import PostForm

class PostListView(ListView):
    model = Post
    template_name = 'testapp/list.html'

class PostDetailView(DetailView):
    model = Post
    template_name = 'testapp/detail.html'

class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'testapp/form.html'
    success_url = reverse_lazy('post-list')

class PostUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'testapp/form.html'
    success_url = reverse_lazy('post-list')
