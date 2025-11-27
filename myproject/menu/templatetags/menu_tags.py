from django import template
from django.utils.safestring import mark_safe
from menu.models import Menu

register = template.Library()


@register.simple_tag(takes_context=True)
def draw_menu(context, menu_name):
    request = context['request']
    current_path = request.path

    try:
        menu = Menu.objects.prefetch_related('items__children').get(name=menu_name)
    except Menu.DoesNotExist:
        return ''

    top_items = menu.items.filter(parent=None)

    def render_item(item):
        active = current_path == item.get_url()
        child_html = ''.join(render_item(child) for child in item.children.all())
        is_expanded = active or bool(child_html)
        classes = []
        if active:
            classes.append('active')
        if is_expanded:
            classes.append('expanded')
        html = f'<li class="{" ".join(classes)}">'
        html += f'<a href="{item.get_url()}">{item.title}</a>'
        if child_html:
            html += f'<ul>{child_html}</ul>'
        html += '</li>'
        return html

    html = ''.join(render_item(item) for item in top_items)
    return mark_safe(f'<ul class="menu">{html}</ul>')
