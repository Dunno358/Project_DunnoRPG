import re

from django.core.exceptions import ValidationError

from .city_discounts import CITY_SHOPS


CITY_SHOP_NAME_KEYS = (*CITY_SHOPS, "Uzdrowiciel", "Naprawa")


def parse_city_shop_names(value):
    names = {}
    shops = {shop.casefold(): shop for shop in CITY_SHOP_NAME_KEYS}
    for entry in re.split(r"[,;]", value or ""):
        if not entry.strip():
            continue
        name, separator, label = entry.partition(":")
        shop = shops.get(name.strip().casefold())
        label = label.strip()
        if not separator or shop is None or not label:
            raise ValidationError(
                "Podaj nazwę sklepu i nową nazwę, np. Kowal:Broń;Płatnerz:Pancerze."
            )
        if shop in names:
            raise ValidationError("Każdy sklep może wystąpić tylko raz.")
        names[shop] = label
    return names


def validate_city_shop_names(value):
    parse_city_shop_names(value)
