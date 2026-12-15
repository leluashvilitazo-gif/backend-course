from django.urls import path

from . import views

urlpatterns = [
    path("", views.menu, name="menu"),
    path("all/", views.all_concerts, name="all_concerts"),
    path("rock-night/", views.concert_detail, {"slug": "rock-night"}, name="concert_detail"),
    path("cheap/", views.cheap, name="cheap"),
    path("summer/", views.summer, name="summer"),
    path("tbilisi-or-cheap/", views.tbilisi_or_cheap, name="tbilisi_or_cheap"),
    path("jazz-outside-tbilisi/", views.jazz_outside_tbilisi, name="jazz_outside_tbilisi"),
    path("search/", views.search, name="search"),
    path("sold-out/", views.sold_out, name="sold_out"),
    path("top-revenue/", views.top_revenue, name="top_revenue"),
    path("venues/", views.venues, name="venues"),
]