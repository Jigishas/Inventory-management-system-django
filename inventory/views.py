from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from .models import Item


class ItemListView(ListView):
    model = Item
    template_name = 'inventory/item_list.html'
    context_object_name = 'items'
    paginate_by = 10


class ItemDetailView(DetailView):
    model = Item
    template_name = 'inventory/item_detail.html'
    context_object_name = 'item'


class ItemCreateView(SuccessMessageMixin, CreateView):
    model = Item
    template_name = 'inventory/item_form.html'
    fields = ['name', 'description', 'quantity', 'price']
    success_url = reverse_lazy('item_list')
    success_message = "Item '%(name)s' was created successfully."


class ItemUpdateView(SuccessMessageMixin, UpdateView):
    model = Item
    template_name = 'inventory/item_form.html'
    fields = ['name', 'description', 'quantity', 'price']
    success_url = reverse_lazy('item_list')
    success_message = "Item '%(name)s' was updated successfully."


class ItemDeleteView(SuccessMessageMixin, DeleteView):
    model = Item
    template_name = 'inventory/item_confirm_delete.html'
    success_url = reverse_lazy('item_list')
    success_message = "Item was deleted successfully."

