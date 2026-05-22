from django.urls import path
from .views import FileListView, FileUploadView, SignUpView, FileUpdateView, FileDeleteView

urlpatterns = [
    path('', FileListView.as_view(), name='file-list'),
    path('upload/', FileUploadView.as_view(), name='file-upload'),
    path('signup/', SignUpView.as_view(), name='signup'),
    
    # New CRUD URLs
    path('file/<int:pk>/edit/', FileUpdateView.as_view(), name='file-edit'),
    path('file/<int:pk>/delete/', FileDeleteView.as_view(), name='file-delete'),
]