from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.utils.i18n import gettext as _

def lang_btn():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text="Uzbek"),
        KeyboardButton(text="English"),
        KeyboardButton(text="Russian")
    ])
    rkb.adjust(3)
    return rkb.as_markup(resize_keyboard=True)


def menu_btn():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text=_("Change language"))
    ])
    rkb.adjust(1)
    return rkb.as_markup(resize_keyboard=True)






