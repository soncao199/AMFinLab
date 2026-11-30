"""Định tuyến URL cho AM Fin Lab."""

from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView

admin.site.site_header = "AM Fin Lab"
admin.site.site_title = "AM Fin Lab Admin"
admin.site.index_title = "Trang quản trị"

urlpatterns = [
    path("admin/", admin.site.urls),
    # Tạm thời: vào trang chủ sẽ tự chuyển sang trang admin
    path("", RedirectView.as_view(url="/admin/", permanent=False)),
]
