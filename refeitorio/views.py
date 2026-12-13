
from django.urls import reverse_lazy
from django.views.generic import (ListView, CreateView, UpdateView, DeleteView, TemplateView, DetailView)
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Aluno, Turma
from .forms import AlunoForm, TurmaForm, CadastroUsuarioForm


class IndexTemplateView(LoginRequiredMixin, TemplateView):
    template_name = 'refeitorio/index.html'

class AlunoListView(LoginRequiredMixin, ListView):
    model = Aluno
    template_name = 'refeitorio/aluno_list.html'
    context_object_name = 'alunos'

class AlunoCreateView(LoginRequiredMixin, CreateView):
    model = Aluno
    form_class = AlunoForm
    template_name = 'refeitorio/aluno_create.html'
    success_url = reverse_lazy('aluno_list')

class AlunoUpdateView(LoginRequiredMixin, UpdateView):
    model = Aluno
    form_class = AlunoForm
    template_name = 'refeitorio/aluno_create.html'
    success_url = reverse_lazy('aluno_list')

class AlunoDeleteView(LoginRequiredMixin, DeleteView):
    model = Aluno
    template_name = 'refeitorio/aluno_delete.html'
    success_url = reverse_lazy('aluno_list')

class AlunoDetailView(LoginRequiredMixin, DetailView):
    model = Aluno
    template_name = 'refeitorio/aluno_detail.html'



class TurmaListView(LoginRequiredMixin, ListView):
    model = Turma
    template_name = 'refeitorio/turma_list.html'
    context_object_name = 'turmas'

class TurmaCreateView(LoginRequiredMixin, CreateView):
    model = Turma
    form_class = TurmaForm
    template_name = 'refeitorio/turma_create.html'
    success_url = reverse_lazy('turma_list')

class TurmaUpdateView(LoginRequiredMixin, UpdateView):
    model = Turma
    form_class = TurmaForm
    template_name = 'refeitorio/turma_create.html'
    success_url = reverse_lazy('turma_list')

class TurmaDeleteView(LoginRequiredMixin, DeleteView):
    model = Turma
    template_name = 'refeitorio/turma_delete.html'
    success_url = reverse_lazy('turma_list')

class TurmaDetailView(LoginRequiredMixin, DetailView):
    model = Turma
    template_name = 'refeitorio/turma_detail.html'
    

class CadastroView(CreateView):
    form_class = CadastroUsuarioForm
    template_name = 'registration/cadastro.html'
    success_url = reverse_lazy('login')