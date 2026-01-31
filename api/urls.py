from view import BaseView
from django.urls import path


urlpatters = [
    path('v1/', BaseView.as_view(actions="multi"), name='v1')
]