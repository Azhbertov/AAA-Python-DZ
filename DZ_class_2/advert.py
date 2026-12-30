import json
import keyword
from types import SimpleNamespace
from typing import Any, Dict, List


def easy_append(obj: object, key: str, value: Any) -> None:
    if keyword.iskeyword(key):
        setattr(obj, str(key) + '_', value)
    else:
        setattr(obj, key, value)


def make_sub_object(listing: Dict[str, Any]) -> SimpleNamespace:
    obj = SimpleNamespace()
    initial(obj, listing)
    return obj


def make_sub_list(value: List[Any]) -> List[Any]:
    sub_list = []
    for val in value:
        if isinstance(val, dict):
            sub_list.append(make_sub_object(val))
        elif isinstance(val, list):
            sub_list.append(make_sub_list(val))
        else:
            sub_list.append(val)
    return sub_list


def initial(self: object, listing: Dict[str, Any]) -> None:
    for key, value in listing.items():
        if isinstance(value, list):
            easy_append(self, key, make_sub_list(value))
        elif isinstance(value, dict):
            easy_append(self, key, make_sub_object(value))
        else:
            easy_append(self, key, value)


class Advert:
    def __init__(self, listing: Dict[str, Any]) -> None:
        if 'title' not in listing:
            raise ValueError('Нет ключа "title"')
        if 'price' not in listing:
            self.price = 0

        initial(self, listing)

    def __str__(self) -> str:
        return f'{self.title} | {self.price} ₽'

    @property
    def price(self) -> int:
        return self._price

    @price.setter
    def price(self, value: int) -> None:
        if value < 0:
            raise ValueError('Цена не может быть отрицательной')
        self._price = value


class SimpleClass:
    def __str__(self) -> str:
        return 'Пример простого класса'


class ColorizeMixin:
    def __str__(self) -> str:
        no_color = super().__str__()
        return f'\x1b[{self.repr_color_code}m{no_color}\x1b[0m'


# В ColoredAdvert вызывается __str__ из ColorizeMixin, а тот вызывает__str__,
# т.к. он следующий в порядке наследования. __init__ из Advert
# т.к. в ColorizeMixin его нет
class ColoredAdvert(ColorizeMixin, Advert):
    repr_color_code = 33


class ColoredAdvertGreen(ColorizeMixin, SimpleClass):
    repr_color_code = 32


if __name__ == '__main__':
    listing = json.loads('''{
        "title": "Вельш-корги",
        "price": 1000,
        "class": "dogs",
        "location": {"address": "Тишково"},
        "photos": [{"url": "https://example.com/corgi.jpg"}]
    }''')
    ad = Advert(listing)
    assert ad.title == 'Вельш-корги'
    assert ad.price == 1000
    assert ad.location.address == 'Тишково'
    assert isinstance(ad.photos, list)
    assert ad.photos[0].url == 'https://example.com/corgi.jpg'
    assert ad.class_ == 'dogs'
    assert str(ad) == 'Вельш-корги | 1000 ₽'
    ad = ColoredAdvert(listing)
    assert str(ad) == '\x1b[33mВельш-корги | 1000 ₽\x1b[0m'
    ad.price = 0
    assert str(ad) == '\x1b[33mВельш-корги | 0 ₽\x1b[0m'
    assert str(ColoredAdvertGreen()) == '\x1b[32mПример простого класса\x1b[0m'

    ad = Advert({
        'title': 'Учебник',
        'details': [[{'class': 'books', 'title': 'Обложка', 'price': -1}]],
        'values': [42, 'текст', True, False, None],
        'mixed': [42, {'class': 'books'}, []],
    })
    details = ad.details[0][0]
    assert details.class_ == 'books'
    assert details.title == 'Обложка'
    assert details.price == -1
    assert ad.values[:2] == [42, 'текст']
    assert ad.values[2] is True
    assert ad.values[3] is False
    assert ad.values[4] is None
    assert ad.mixed[0] == 42
    assert ad.mixed[1].class_ == 'books'
    assert ad.mixed[2] == []

    ad = Advert({'title': 'Учебник'})
    assert ad.price == 0
    ad.price = 200
    assert ad.price == 200
    assert str(ad) == 'Учебник | 200 ₽'

    try:
        Advert({'price': 200})
    except ValueError:
        pass
    else:
        raise AssertionError('Должен был быть ValueError что нет title')

    try:
        Advert({'location': {'title': 'Казань'}})
    except ValueError:
        pass
    else:
        raise AssertionError('Должен был быть ValueError что нет title')

    try:
        Advert({'title': 'Учебник', 'price': -1})
    except ValueError:
        pass
    else:
        raise AssertionError(
            'Должен был быть ValueError что создается отрицательная цена'
        )

    try:
        ad.price = -1
    except ValueError:
        pass
    else:
        raise AssertionError(
            'Должен был быть ValueError что присваивается отрицательная цена'
        )
    assert ad.price == 200

    print('Проверки прошли')
