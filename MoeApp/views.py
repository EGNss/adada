from django.shortcuts import render, redirect
from .models import Person

posts = [
    {"id": 1, "title": "moy perviy post", "content": "Privet Mir!"},
    {"id": 2, "title": "Vtoroy Post", "content": "Eto testoviy post"},
]

def post_list(request):
    return render(request, 'post_list.html', {'posts': posts})

def post_detail(request, post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    return render(request, 'post_detail.html', {'posts': posts})

def post_create(request):
    if request.method == 'POST':
        new_post = {
            "id": len(posts) +1,
            "title": request.POST.get("title"),
            "content": request.POST.get("content"),
        }
        posts.append(new_post)
        return redirect ('post_list')
    return render(request, 'post_create.html')

    