"""
URL configuration for movieactors project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

def home_view(request):
    html = """
    <body style="font-family:sans-serif; text-align:center; padding-top:50px; background:#f0f2f5;">
        <div style="background:white; display:inline-block; padding:30px; border-radius:15px; shadow:0 5px 15px rgba(0,0,0,0.1);">
            <h1>🎬 Actor Data Integrator</h1>
            <form action="/api/v1/actor-summary/" method="get">
                <input type="text" name="name" placeholder="Search Actor..." style="padding:10px; width:200px; border-radius:5px; border:1px solid #ccc;">
                <button type="submit" style="padding:10px; background:#00b894; color:white; border:none; border-radius:5px; cursor:pointer;">Search</button>
            </form>
            <br>
            <a href="/api/docs/" style="color:#6c5ce7; text-decoration:none; font-weight:bold;">📖 View Swagger Docs</a>
        </div>
    </body>
    """
    return HttpResponse(html)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view),
    path('api/', include('movieactorsapp.urls')), # Versioning handled in app urls
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]

