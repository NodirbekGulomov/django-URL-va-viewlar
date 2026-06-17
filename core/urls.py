from django.urls import path

from core import views

urlpatterns = [
    path("", views.home),
    path("about/", views.about),
    path("contact/", views.contact),
    path("hello/<str:name>", views.hello),
    path("square/<int:number>", views.square),
    path("profile/<str:username>", views.profile),
    path("search/", views.search),
    path("add/", views.add),
]
