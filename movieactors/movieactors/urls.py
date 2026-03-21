from django.contrib import admin
from django.urls import path, include
<<<<<<< Updated upstream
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
=======
from django.http import JsonResponse
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView # <--- ADD THIS

# The home view function
from django.http import HttpResponse # Change JsonResponse to HttpResponse

def home_view(request):
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Movie Actor Integrator</title>
        <style>
            body { font-family: 'Segoe UI', sans-serif; background-color: #f4f7f6; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
            .container { background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); text-align: center; width: 100%; max-width: 450px; }
            h1 { color: #2d3436; }
            .search-box { margin: 20px 0; display: flex; gap: 10px; }
            input { flex: 1; padding: 12px; border: 1px solid #dfe6e9; border-radius: 8px; outline: none; }
            button { padding: 12px 20px; background: #00b894; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: bold; }
            .btn-docs { display: block; text-decoration: none; padding: 12px; background: #6c5ce7; color: white; border-radius: 8px; margin-top: 10px; font-weight: bold; }
            button:hover, .btn-docs:hover { opacity: 0.9; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎬 Actor Search</h1>
            <p>Enter an actor's name to see their career stats</p>
            
            <form action="/api/v1/actor-summary/" method="get" class="search-box">
                <input type="text" name="name" placeholder="e.g. Robert Downey Jr." required>
                <button type="submit">Search</button>
            </form>

            <a href="/api/docs/" class="btn-docs">📖 View API Documentation</a>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html_content)
>>>>>>> Stashed changes

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view),
<<<<<<< Updated upstream
    path('api/', include('movieactorsapp.urls')), # Versioning handled in app urls
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]

=======
    path('api/', include('movieactorsapp.urls')),
    
    # Swagger Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
>>>>>>> Stashed changes
