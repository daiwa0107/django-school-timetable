from django import template

register = template.Library()

@register.filter
def range_filter(value):
    return range(1, int(value) + 1)

@register.filter
def get_item(value, key):
    try:
        return value[key]
    except (IndexError, KeyError, TypeError):
        return None

@register.filter
def dict_get(d, key):
    if not d:
        return ""
    return d.get(key, "")

@register.filter
def get_attr(obj, attr):
    if not obj:
        return ""
    return getattr(obj, attr, "") or ""

@register.filter
def attr(obj, attr):
    return getattr(obj, attr, "")


@register.filter
def get_teacher(obj, idx):
    return getattr(obj, f"teacher_{idx}", "")

@register.filter
def get_course(obj, idx):
    return getattr(obj, f"course_{idx}", "")

@register.filter
def index(lst, i):
    try:
        return lst[i]
    except:
        return ""