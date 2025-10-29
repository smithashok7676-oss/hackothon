from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('mark-cleaned/<int:report_id>/', views.mark_cleaned, name='mark_cleaned'),
    path('assign-team/<int:report_id>/', views.assign_team, name='assign_team'),
    path('upload-waste/', views.upload_waste, name='upload_waste'),
    # path('report-location/', views.report_location, name='report_location'),
    # path('report-waste/', views.report_waste, name='report_waste'),
    # path('report-waste-page/', views.report_waste_page, name='report_waste_page'),
    # path('rewards-dashboard/', views.rewards_dashboard, name='rewards_dashboard'),

    # ✅ Add this line for AI waste detection
    # path('waste-detect/', views.waste_detect, name='waste_detect'),
]