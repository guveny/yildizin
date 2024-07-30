from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from apps.pages.views import PageViewSet
from apps.blogs.views import BlogViewSet
from apps.users.views import CustomUserViewSet, RoleViewSet, CreateUserViewSet, CustomTokenObtainPairView, current_user
from rest_framework_simplejwt.views import TokenRefreshView
from django.conf.urls.static import static
from django.conf import settings

router = routers.DefaultRouter()
router.register(r'pages', PageViewSet)
router.register(r'blogs', BlogViewSet)
router.register(r'users', CustomUserViewSet, basename='customuser')
router.register(r'roles', RoleViewSet, basename='role')
router.register(r'create-user', CreateUserViewSet, basename='createuser')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('accounts/', include('allauth.urls')),
    path('api/media/', include('media.urls')),
    path('api/users/me/', current_user, name='current_user'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


