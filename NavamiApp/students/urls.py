from django.urls import path
from .views import (
    DashboardView, StudentListView, StudentDetailView, StudentCreateView,
    StudentUpdateView, StudentDeleteView, AchievementCreateView,
    AchievementUpdateView, AchievementDeleteView, approve_achievement,
    reject_achievement, CustomLoginView
)
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('students/', StudentListView.as_view(), name='student_list'),
    path('students/create/', StudentCreateView.as_view(), name='student_create'),
    path('students/<int:pk>/', StudentDetailView.as_view(), name='student_detail'),
    path('students/<int:pk>/update/', StudentUpdateView.as_view(), name='student_update'),
    path('students/<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),
    
    path('achievements/create/', AchievementCreateView.as_view(), name='achievement_create'),
    path('achievements/<int:pk>/update/', AchievementUpdateView.as_view(), name='achievement_update'),
    path('achievements/<int:pk>/delete/', AchievementDeleteView.as_view(), name='achievement_delete'),
    path('achievements/<int:pk>/approve/', approve_achievement, name='achievement_approve'),
    path('achievements/<int:pk>/reject/', reject_achievement, name='achievement_reject'),
    
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='dashboard'), name='logout'),
]
