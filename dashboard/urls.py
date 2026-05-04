from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.dashboard_login, name='login'),
    path('logout/', views.dashboard_logout, name='logout'),

    path('profile/', views.profile_manage, name='profile'),

    path('skills/', views.skill_list, name='skill_list'),
    path('skills/create/', views.skill_create, name='skill_create'),
    path('skills/<int:pk>/edit/', views.skill_edit, name='skill_edit'),
    path('skills/<int:pk>/delete/', views.skill_delete, name='skill_delete'),

    path('education/', views.education_list, name='education_list'),
    path('education/create/', views.education_create, name='education_create'),
    path('education/<int:pk>/edit/', views.education_edit, name='education_edit'),
    path('education/<int:pk>/delete/', views.education_delete, name='education_delete'),

    path('projects/', views.project_list, name='project_list'),
    path('projects/create/', views.project_create, name='project_create'),
    path('projects/<int:pk>/edit/', views.project_edit, name='project_edit'),
    path('projects/<int:pk>/delete/', views.project_delete, name='project_delete'),

    path('certifications/', views.certification_list, name='certification_list'),
    path('certifications/create/', views.certification_create, name='certification_create'),
    path('certifications/<int:pk>/edit/', views.certification_edit, name='certification_edit'),
    path('certifications/<int:pk>/delete/', views.certification_delete, name='certification_delete'),

    path('leadership/', views.leadership_list, name='leadership_list'),
    path('leadership/create/', views.leadership_create, name='leadership_create'),
    path('leadership/<int:pk>/edit/', views.leadership_edit, name='leadership_edit'),
    path('leadership/<int:pk>/delete/', views.leadership_delete, name='leadership_delete'),

    path('interests/', views.interest_list, name='interest_list'),
    path('interests/create/', views.interest_create, name='interest_create'),
    path('interests/<int:pk>/edit/', views.interest_edit, name='interest_edit'),
    path('interests/<int:pk>/delete/', views.interest_delete, name='interest_delete'),

    path('messages/', views.message_list, name='message_list'),
    path('messages/<int:pk>/', views.message_detail, name='message_detail'),
    path('messages/<int:pk>/delete/', views.message_delete, name='message_delete'),
]
