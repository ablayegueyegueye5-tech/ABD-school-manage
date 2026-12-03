from django.contrib import admin
from django.urls import include, path

from students.views import about, home, teacher_list

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("teachers/", teacher_list, name="teachers"),
    path("students/", include("students.urls")),
    path("accounts/", include("accounts.urls")),
]