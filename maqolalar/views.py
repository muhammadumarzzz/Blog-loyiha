from django.views.generic import ListView, DetailView, TemplateView, RedirectView
from .models import Maqola


class MaqolaList(ListView):
    model = Maqola
    template_name = 'maqolalar/royxat.html'
    context_object_name = 'maqolalar'
    paginate_by = 5


    def get_queryset(self):
        queryset = Maqola.objects.filter(chop_etilgan=True).order_by('-sana')

        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(sarlavha__icontains=q)
        return queryset


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami'] = Maqola.objects.filter(chop_etilgan=True).count()
        context['sarlavha'] = 'Barcha maqolalar'
        return context


class MaqolaDetail(DetailView):
    model = Maqola
    template_name = 'maqolalar/detail.html'
    context_object_name = 'maqola'


    def get_object(self, queryset=None):
        obj = super().get_object(queryset=queryset)
        obj.korishlar += 1
        obj.save(update_fields=['korishlar'])
        return obj


class BizHaqimizda(TemplateView):
    template_name = 'maqolalar/about.html'


class EskiSahifa(RedirectView):
    pattern_name = 'royxat'