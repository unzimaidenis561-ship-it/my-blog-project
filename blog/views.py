from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
import random

# Sample data
blogs = [
    "Learning Django has been a great experience. It makes web development easier and more fun.",
    "Today, I explored how Django templates work and how context data is passed into HTML files.",
    "My next goal is to deploy my Django app online so the world can see my first project!"
]

images = [
    "https://picsum.photos/seed/pic1/600/400",
    "https://picsum.photos/seed/pic2/600/400",
    "https://picsum.photos/seed/pic3/600/400"
]

def blog(request):
    random_blog = random.choice(blogs)
    random_image = random.choice(images)
    context = {'blog': random_blog, 'image': random_image}
    return render(request, 'blog/blog.html', context)

def show_all(request):
    context = {'blogs': blogs, 'images': images}
    return render(request, 'blog/show_all.html', context)

def about(request):
    return render(request, 'blog/about.html')
