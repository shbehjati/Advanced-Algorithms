from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Course, Assignment, Submission, Student
from .forms import SubmissionForm

class StudentRegistrationView(CreateView):
    form_class = UserCreationForm
    template_name = 'course_management/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        user = form.save()
        Student.objects.create(user=user)
        return super().form_valid(form)

class StudentLoginView(View):
    def get(self, request):
        form = AuthenticationForm()
        return render(request, 'course_management/login.html', {'form': form})

    def post(self, request):
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('course_list')
        return render(request, 'course_management/login.html', {'form': form})

class StudentLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')

class CourseListView(LoginRequiredMixin, ListView):
    model = Course
    template_name = 'course_management/course_list.html'
    context_object_name = 'courses'

class CourseDetailView(LoginRequiredMixin, DetailView):
    model = Course
    template_name = 'course_management/course_detail.html'
    context_object_name = 'course'

class AssignmentSubmissionView(LoginRequiredMixin, CreateView):
    model = Submission
    form_class = SubmissionForm
    template_name = 'course_management/submit_assignment.html'

    def form_valid(self, form):
        form.instance.student = self.request.user.student
        form.instance.assignment = get_object_or_404(Assignment, pk=self.kwargs['assignment_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('course_detail', kwargs={'pk': self.object.assignment.course.pk})
