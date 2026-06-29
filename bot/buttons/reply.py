from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.utils.i18n import gettext as _

def lang_btn():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text="Uzbek"),
        KeyboardButton(text="English")
    ])
    rkb.adjust(3)
    return rkb.as_markup(resize_keyboard=True)


def menu_btn():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text=_("Change language")),
        KeyboardButton(text=_("Products")),
        KeyboardButton(text=_("Contact with us"))
    ])
    rkb.adjust(1,1,1)
    return rkb.as_markup(resize_keyboard=True)






