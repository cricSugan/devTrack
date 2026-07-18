from django.urls import path
from issues.views import reporters_view, sampleFucntion, issues_view


urlpatterns = [
    path('test/', sampleFucntion, name = 'test_function'),
    path('reporters/', reporters_view, name = 'Report_View'),
    path ('issues/', issues_view, name="issues_view"),
]