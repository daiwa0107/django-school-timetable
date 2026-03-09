from django.shortcuts import render
from schedule.model_map import MODEL_MAP

def validate_page_type(view_func):
    def _wrapped(request, *args, **kwargs):
        page_type = kwargs.get('page_type') 
        if page_type not in MODEL_MAP:
            return render(request, '404.html', status=404)
        return view_func(request, *args, **kwargs)
    return _wrapped