from django.urls import path
from .views import (
    StudentRegistrationView,
    StudentLoginView,
    StudentLogoutView,
    CourseListView,
    CourseDetailView,
    AssignmentSubmissionView,
)

urlpatterns = [
    path('register/', StudentRegistrationView.as_view(), name='register'),
    path('login/', StudentLoginView.as_view(), name='login'),
    path('logout/', StudentLogoutView.as_view(), name='logout'),
    path('', CourseListView.as_view(), name='course_list'),
    path('<int:pk>/', CourseDetailView.as_view(), name='course_detail'),
    path('assignment/<int:assignment_id>/submit/', AssignmentSubmissionView.as_view(), name='submit_assignment'),
]
