from django.shortcuts import render, redirect
from django.http import HttpResponseNotFound, HttpResponse
import markdown2
from . import util

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    
    if content is None:
        return HttpResponseNotFound(f"<h1>Page not found</h1><p>The requested page '{title}' does not exist.</p>")
    
    html_content = markdown2.markdown(content)
    
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": html_content
    })

def search(request):
    query = request.GET.get("q", "")
    
    entries = util.list_entries()
    
    if query in entries:
        return redirect("entry", title=query)
    
    results = [entry for entry in entries if query.lower() in entry.lower()]
    
    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": results
    })
def create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/create.html", {
                "error": "An entry with this title already exists.",
                "title": title,
                "content": content
            })

        util.save_entry(title, content)
        return redirect("entry", title=title)
    
    return render(request, "encyclopedia/create.html")
def edit(request, title):
    content = util.get_entry(title)
    
    if content is None:
        return HttpResponseNotFound(f"<h1>Page not found</h1><p>The page '{title}' does not exist.</p>")
    
    if request.method == "POST":
        new_content = request.POST.get("content")
        util.save_entry(title, new_content)
        return redirect("entry", title=title)
    
    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })
import random

def random_page(request):
    entries = util.list_entries()
    random_title = random.choice(entries)
    return redirect("entry", title=random_title)
