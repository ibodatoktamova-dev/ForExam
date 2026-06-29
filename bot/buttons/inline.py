from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


# def inline_button():
#     ikb = InlineKeyboardBuilder()
#     ikb.add(*[
#         InlineKeyboardButton(text="btn1", callback_data="1"),
#         InlineKeyboardButton(text="btn2", callback_data="2"),
#         InlineKeyboardButton(text="btn3", callback_data="3"),
#         InlineKeyboardButton(text="btn4", callback_data="4"),
#         InlineKeyboardButton(text="Admin", url='https://t.me/Sanjarbek_Ashurboyev'),
#     ])
#     ikb.adjust(2, repeat=True)
#     return ikb.as_markup()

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






