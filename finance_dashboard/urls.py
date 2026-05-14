from django.contrib import admin
from django.urls import path, include
from expenses import views as expense_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/register/', expense_views.register, name='register'),
    path('', include('expenses.urls')),
]
