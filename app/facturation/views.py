from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.db import transaction
from .models import Produit, Facture
from .forms import LigneFactureFormSet, ProduitForm

class ProduitListView(ListView):
    model = Produit
    template_name = 'facturation/produit_list.html'
    context_object_name = 'produits'
    paginate_by = 10

    def get_queryset(self):
        queryset = Produit.objects.all().order_by('id')
        self.search_query = self.request.GET.get('q', '').strip()
        if self.search_query:
            queryset = queryset.filter(nom__icontains=self.search_query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = getattr(self, 'search_query', '')
        return context

class ProduitCreateView(CreateView):
    model = Produit
    form_class = ProduitForm
    template_name = 'facturation/produit_form.html'
    success_url = reverse_lazy('produit_list')

class ProduitUpdateView(UpdateView):
    model = Produit
    form_class = ProduitForm
    template_name = 'facturation/produit_form.html'
    success_url = reverse_lazy('produit_list')

class ProduitDeleteView(DeleteView):
    model = Produit
    template_name = 'facturation/produit_confirm_delete.html'
    success_url = reverse_lazy('produit_list')

class FactureCreateView(CreateView):
    model = Facture
    template_name = 'facturation/facture_form.html'
    fields = [] 
    success_url = reverse_lazy('facture_list') 

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['lignes'] = LigneFactureFormSet(self.request.POST)
        else:
            data['lignes'] = LigneFactureFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        lignes = context['lignes']
        if not lignes.is_valid():
            return self.render_to_response(self.get_context_data(form=form))

        with transaction.atomic():
            self.object = form.save()
            lignes.instance = self.object
            lignes.save()
                
        return super().form_valid(form)

class FactureDetailView(DetailView):
    model = Facture
    template_name = 'facturation/facture_detail.html'
    context_object_name = 'facture'


class FactureListView(ListView):
    model = Facture
    template_name = 'facturation/facture_list.html'
    context_object_name = 'factures'
    paginate_by = 10
    ordering = ['-date_creation']