from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.urls import reverse

from schedule.constants import MIN_ROWS_DISPLAY
from schedule.model_map import MODEL_MAP
from schedule.decorators import validate_page_type
from schedule.utils import save_table_post_data


@validate_page_type
@require_http_methods(["GET", "POST"])
def role_room(request, page_type):
    cfg = MODEL_MAP[page_type]
    Model = MODEL_MAP[page_type]["model"]
    field_name = MODEL_MAP[page_type]["management_detail"]

    if request.method == 'POST':
        fields = {
            "id": "id_{row}",
            field_name: f"{field_name}_{{row}}"
        }
        return save_table_post_data(
            request,
            Model,
            fields,
            redirect_name='role_room',
            redirect_kwargs={'page_type': page_type}
        )
    # GET処理
    existing_data = list(Model.objects.all().order_by('id'))
    while len(existing_data) < MIN_ROWS_DISPLAY:
        existing_data.append(Model())  

    MODEL = {
        "model": Model,
        "page_title": cfg.get("page_title", ""),
        "placeholders": cfg.get("placeholders", []),
        "field_name": field_name,
        "management_detail": cfg.get("management_detail", ""),
        "back_url": reverse("school_management"),
    }

    context = {
        'existing_data': existing_data,
        'page_type': page_type,
        'field_name': field_name, 
        "MODEL": MODEL,
        'back_url': reverse("school_management"),  
        **cfg,  
    }

    return render(request, 'schedule/input/school_management/role_room.html', context)
