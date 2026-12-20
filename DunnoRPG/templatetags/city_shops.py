from threading import Lock

from django import template
from django.templatetags.static import static


register = template.Library()


class CityShopsNode(template.Node):
    """Keep only the latest public shop HTML for this block in the compiled template."""

    def __init__(self, nodelist):
        self.nodelist = nodelist
        self.lock = Lock()
        self.version = None

    def render(self, context):
        version = (context['shop_version'], static('DunnoRPG/'))
        # Concurrent requests for the same stock share the first render.
        with self.lock:
            if self.version != version:
                self.html = self.nodelist.render(context.new(context['shops']))
                self.version = version
            return self.html


@register.tag
def city_shops(parser, token):
    nodelist = parser.parse(('endcity_shops',))
    parser.delete_first_token()
    return CityShopsNode(nodelist)
