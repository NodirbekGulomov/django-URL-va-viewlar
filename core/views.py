from django.http import HttpResponse
from django.shortcuts import render


# Create your views here.
def home(request):
    return HttpResponse("Welcome to my Django project")


def about(request):
    return HttpResponse("about")


def contact(request):
    return HttpResponse("contact")


def hello(request, name):
    return HttpResponse(f"Hello {name}!")


def square(request, number):
    return HttpResponse(f"{number}^2={number**2}")


def profile(request, username):
    return HttpResponse(f"{username}")


def search(request):
    query_params = request.GET
    q = query_params.get("q")
    if q:
        return HttpResponse(f"You searched for: {q}")
    return HttpResponse("Search keyword not provided")


def add(request):
    query_params = request.GET
    a = query_params.get("a")
    b = query_params.get("b")
    return HttpResponse(f"Result: {a+b}")
