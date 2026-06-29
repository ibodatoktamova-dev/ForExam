from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.utils.i18n import gettext as _



def products_button():
    ikb = InlineKeyboardBuilder()
    ikb.add(*[
        InlineKeyboardButton(text=_("Clothes"), callback_data="clothes"),
        InlineKeyboardButton(text=_("Electronics"), callback_data="electronics"),
        InlineKeyboardButton(text=_("Food"), callback_data="food"),
        InlineKeyboardButton(text=_("Back"), callback_data="back")
    ])
    ikb.adjust(2, repeat=True)
    return ikb.as_markup()


def clothes_button():
    ikb = InlineKeyboardBuilder()
    ikb.add(*[
        InlineKeyboardButton(text=_("T-shirts"), callback_data="t-shirts"),
        InlineKeyboardButton(text=_("Trousers"), callback_data="trousers"),
        InlineKeyboardButton(text=_("Back"), callback_data="back2")
    ])
    ikb.adjust(1,1,1)
    return ikb.as_markup()


def electronics_button():
    ikb = InlineKeyboardBuilder()
    ikb.add(*[
        InlineKeyboardButton(text=_("Smartphones"), callback_data="smartphones"),
        InlineKeyboardButton(text=_("Laptops"), callback_data="laptops"),
        InlineKeyboardButton(text=_("Back"), callback_data="back3")
    ])
    ikb.adjust(1,1,1)
    return ikb.as_markup()


def food_button():
    ikb = InlineKeyboardBuilder()
    ikb.add(*[
        InlineKeyboardButton(text=_("Bakery"), callback_data="bakery"),
        InlineKeyboardButton(text=_("Desserts"), callback_data="desserts"),
        InlineKeyboardButton(text=_("Back"), callback_data="back4")
    ])
    ikb.adjust(1,1,1)
    return ikb.as_markup()



# def pagination(page, max_page):
#     ikb = InlineKeyboardBuilder()
#     buttons = []
#     if page > 0:
#         buttons.append(InlineKeyboardButton(text='Prev', callback_data=f"page_{page-1}"))
#     if page < max_page-1:
#         buttons.append(InlineKeyboardButton(text='Next', callback_data=f"page_{page+1}"))
#     ikb.add(*buttons)
#     ikb.adjust(2)
#     return ikb.as_markup()






