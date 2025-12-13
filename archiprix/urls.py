from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Authentification
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Notre Application
    path('', include('concours.urls')),
]

# --- CONFIGURATION DEBUG & MEDIAS ---
if settings.DEBUG:
    # 1. Servir les médias (Images uploadées)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
    # 2. Activer la Debug Toolbar
    import debug_toolbar
    urlpatterns += [
        path('__debug__/', include(debug_toolbar.urls)),
    ]
