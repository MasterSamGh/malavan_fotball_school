from django.shortcuts import render,get_object_or_404
from .models import PostBlog


# Create your views here.

def post_show(request):
    post_list = PostBlog.objects.filter(status='pub')
    return render(request, 'blog/show_blog.html', {'posts': post_list})


def post_details(request, id):
    post = get_object_or_404(PostBlog,id=id,status='pub')
    return render(request, 'blog/details_blog.html', {'post': post})
