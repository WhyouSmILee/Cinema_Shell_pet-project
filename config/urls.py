from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("movies/", include("catalog.urls")),
    path(
        "",
        RedirectView.as_view(pattern_name="catalog:movie_list", permanent=False),
        name="home",
    ),
]
