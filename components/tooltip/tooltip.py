from django_components import Component, register


@register("tooltip")
class Tooltip(Component):
    """
    Tooltip rendered as a popover in the browser's top layer, anchored to the wrapped element.

    Unlike daisyUI's CSS tooltip it can't be clipped by, or add scrollbars to, an
    `overflow-*` container (e.g. table wrappers), so it can always open on top.
    """

    template_name = "template.html"

    def get_context_data(self, text: str, **kwargs):
        return {"text": text}
