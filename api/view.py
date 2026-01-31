from rest_framework import views
from actions import multi_object, single_object

class BaseView(views.APIView):
    multi_action = multi_object
    single_action = single_object
    
    def as_view(cls, actions=None, **initkwargs):
        if actions is "multi":
            actions = cls.multi_action
        elif actions is "single":
            actions = cls.single_action
        return super().as_view(actions=actions, **initkwargs)
