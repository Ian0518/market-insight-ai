from django.contrib import admin
from django.urls import path
from market_insight import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index) #トップページにアクセスしたら、indexを呼び出す
]
