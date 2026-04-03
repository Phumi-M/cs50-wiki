import random
from django.shortcuts import render, redirect
from django.contrib import messages 
from django import forms 
from markdown2 import Markdown 

from . import util
from .forms import NewEntryForm, EditEntryForm 


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": f"The requested page titled '{title}' was not found."
        }, status=404)
    else:
        markdowner = Markdown()
        html_content = markdowner.convert(content)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": html_content
        })


def search(request):
    if request.method == "POST":
        query = request.POST.get('q').lower()
        all_entries = util.list_entries()
        
        for entry in all_entries:
            if entry.lower() == query:
                return redirect("entry", title=entry)
        
        results = []
        for entry in all_entries:
            if query in entry.lower():
                results.append(entry)
                
        return render(request, "encyclopedia/search_results.html", {
            "entries": results, 
            "query": query.upper() 
        })
    return redirect("index")


def create(request):
    if request.method == "POST":
        form = NewEntryForm(request.POST)

        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]

            if util.get_entry(title) is not None:
                messages.error(request, f"An entry already exists with the title: '{title}'.")
                return render(request, "encyclopedia/create.html", {
                    "form": form 
                })
            else:
                util.save_entry(title, content)
                return redirect("entry", title=title)
        return render(request, "encyclopedia/create.html", {
            "form": form
        })

    else:
        return render(request, "encyclopedia/create.html", {
            "form": NewEntryForm()
        })


def edit(request, title):
    if request.method == "POST":
        form = EditEntryForm(request.POST)

        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]
            
            util.save_entry(title, content)
            
            return redirect("entry", title=title)
        
        return render(request, "encyclopedia/edit.html", {
            "form": form,
            "title": title
        })
        
    else:
        content = util.get_entry(title)
        
        if content is None:
            return render(request, "encyclopedia/error.html", {
                "message": "The entry you tried to edit was not found."
            }, status=404)
        
        form = EditEntryForm(initial={'title': title, 'content': content})
        
        return render(request, "encyclopedia/edit.html", {
            "form": form,
            "title": title
        })
        

def random_page(request):
    entries = util.list_entries()
    
    if entries:
        random_title = random.choice(entries)
        return redirect("entry", title=random_title)
    
    return redirect("index")