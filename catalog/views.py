from django.shortcuts import render


def movie_list(request):
    return render(request, "catalog/movie_list.html")
