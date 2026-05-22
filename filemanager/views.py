from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import VaultFile
from .forms import VaultFileForm
from .forms import CustomUserCreationForm

class FileListView(LoginRequiredMixin, ListView):
    model = VaultFile
    template_name = 'filemanager/file_list.html'
    context_object_name = 'files'

    # Ensure users only see their own files
    def get_queryset(self):
        return VaultFile.objects.filter(user=self.request.user)

class FileUploadView(LoginRequiredMixin, CreateView):
    model = VaultFile
    form_class = VaultFileForm
    template_name = 'filemanager/file_upload.html'
    success_url = reverse_lazy('file-list')

    # Automatically set the user before saving the form
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/signup.html'
    # Redirect users to the login page after they successfully register
    success_url = reverse_lazy('login')

class FileUpdateView(LoginRequiredMixin, UpdateView):
    model = VaultFile
    form_class = VaultFileForm
    # We can reuse our upload template for editing!
    template_name = 'filemanager/file_upload.html' 
    success_url = reverse_lazy('file-list')

    def get_queryset(self):
        # SECURITY: Only allow the user to edit their own files
        return VaultFile.objects.filter(user=self.request.user)

class FileDeleteView(LoginRequiredMixin, DeleteView):
    model = VaultFile
    template_name = 'filemanager/file_confirm_delete.html'
    success_url = reverse_lazy('file-list')

    def get_queryset(self):
        # SECURITY: Only allow the user to delete their own files
        return VaultFile.objects.filter(user=self.request.user)