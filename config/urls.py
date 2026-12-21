
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# IT Help Desk Admin Branding
admin.site.site_header = "IT Help Desk Administration"
admin.site.site_title = "IT Help Desk Admin Portal"
admin.site.index_title = "Welcome to IT Help Desk Management"


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('dashboard.urls')),
    path('tickets/', include('tickets.urls')),
    path('notifications/', include('notifications.urls')),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )