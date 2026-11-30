"""Định tuyến URL cho AM Fin Lab."""

from django.contrib import admin
from django.urls import include, path
from django.utils.functional import lazy
from django.utils.translation import get_language
from django.views.generic import RedirectView

admin.site.site_header = "AM Fin Lab"
admin.site.site_title = "AM Fin Lab Admin"

# Tiêu đề trang chủ admin theo ngôn ngữ đang chọn
INDEX_TITLES = {"vi": "Trang quản trị", "en": "Administration"}
admin.site.index_title = lazy(
    lambda: INDEX_TITLES.get((get_language() or "vi")[:2], INDEX_TITLES["vi"]), str
)()

urlpatterns = [
    path("admin/", admin.site.urls),
    # Xử lý nút chọn ngôn ngữ (lưu lựa chọn vào cookie)
    path("i18n/", include("django.conf.urls.i18n")),
    # Tạm thời: vào trang chủ sẽ tự chuyển sang trang admin
    path("", RedirectView.as_view(url="/admin/", permanent=False)),
]
