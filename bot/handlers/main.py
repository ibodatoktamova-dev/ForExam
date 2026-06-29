from aiogram import F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, BotCommand, CallbackQuery
from aiogram.utils.i18n import gettext as _, I18n
from aiogram.utils.i18n import lazy_gettext as __
from sqlalchemy import insert
from bot.buttons.inline import products_button, clothes_button, electronics_button, food_button
from bot.buttons.reply import lang_btn, menu_btn
from bot.dispatcher import dp
from db.modules import User, session


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.bot.set_my_commands([
        BotCommand(command="/start", description="Qayta boshlash"),
        BotCommand(command="/help", description="Yordam olish uchun"),
    ])
    qry = insert(User).values(name=message.from_user.full_name)
    session.execute(qry)
    session.commit()

    await message.answer(_("Hello, {}!").format(message.from_user.full_name), reply_markup=menu_btn())

@dp.message(F.text == __("Change language"))
async def lang_btn_handler(message: Message, state: FSMContext, i18n: I18n):
    locale = await state.get_value('locale')
    print(locale)
    print(i18n.current_locale)
    await message.answer(text=_("Choose current language edit"), reply_markup=lang_btn())

@dp.message(F.text.in_({"Uzbek", "English"}))
async def choose_lang_handler(message: Message, state: FSMContext, i18n: I18n):
    map_ = {
        "Uzbek": "uz",
        "English": "en"
    }
    code = map_.get(message.text)
    i18n.current_locale = code
    await state.update_data({"locale": code})
    await message.answer(_("Language successfully changed!"), reply_markup=menu_btn())

@dp.message(F.text == __("Products"))
async def products_handler(message: Message, state: FSMContext, i18n: I18n):
    await message.answer(text=_("Products button: "), reply_markup=products_button())

@dp.message(F.text == __("Contact with us"))
async def products_handler(message: Message, state: FSMContext, i18n: I18n):
    await message.answer(text=_("Our phone number:  +998711234567, Email: ouremail1@gmail.com "))

@dp.callback_query(F.data == __("clothes"))
async def products_handler(callback:CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer(text=_("Clothes button: "), reply_markup=clothes_button())
    await callback.answer()

@dp.callback_query(F.data == __("electronics"))
async def products_handler(callback:CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer(text=_("Electronics button: "), reply_markup=electronics_button())
    await callback.answer()

@dp.callback_query(F.data == __("food"))
async def products_handler(callback:CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer(text=_("Food button: "), reply_markup=food_button())
    await callback.answer()

@dp.callback_query(F.data == __("back"))
async def back_handler(callback:CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer(text=_("Main menu: "), reply_markup=menu_btn())
    await callback.answer()

@dp.callback_query(F.data == __("back2"))
async def back2_handler(callback:CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer(text=_("Products button: "), reply_markup=products_button())
    await callback.answer()

@dp.callback_query(F.data == __("back3"))
async def back3_handler(callback:CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer(text=_("Products button: "), reply_markup=products_button())
    await callback.answer()

@dp.callback_query(F.data == __("back4"))
async def back4_handler(callback:CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer(text=_("Products button: "), reply_markup=products_button())
    await callback.answer()


# @dp.callback_query(F.data == "l")
# async def login_handler(callback: CallbackQuery):
#     await callback.message.delete()
#     await callback.message.answer("Login bosildi", reply_markup=reply_button())
#     await callback.answer()

# @dp.callback_query(F.data == "r")
# async def register_handler(callback: CallbackQuery, state: FSMContext):
#     await state.set_state(UserState.username)
#     await callback.message.answer("Username kiriting: ")
#     await callback.answer()
#
# @dp.message(UserState.username)
# async def username_handler(message: Message, state: FSMContext):
#     await state.update_data(username=message.text)
#     await state.set_state(UserState.password)
#     await message.answer("Password kiriting:")
#
# @dp.message(UserState.password)
# async def password_handler(message: Message, state: FSMContext):
#     await state.update_data(password=message.text)
#     await state.set_state(UserState.region)
#     await message.answer("Region tanlang:", reply_markup=region_button())



