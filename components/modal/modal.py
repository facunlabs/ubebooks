from django_components import Component, register

from apps.books_of_accounts.utils import kwargs_to_attrs


@register("modal")
class Modal(Component):
    template_name = "template.html"

    def get_context_data(
        self,
        title: str,
        description: str | None = None,
        id: str | None = None,
        **kwargs,
    ):
        attrs = kwargs_to_attrs(kwargs) | {"class": "modal"}
        if id:
            attrs["id"] = f"{id}_modal"
        return {
            "attrs": attrs,
            "title": title,
            "description": description,
        }
