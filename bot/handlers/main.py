from aiogram import F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, BotCommand
from aiogram.utils.i18n import gettext as _, I18n
from aiogram.utils.i18n import lazy_gettext as __
from sqlalchemy import insert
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

@dp.message(F.text.in_({"Uzbek", "English", "Russian"}))
async def choose_lang_handler(message: Message, state: FSMContext, i18n: I18n):
    map_ = {
        "Uzbek": "uz",
        "English": "en",
        "Russian": "ru"
    }
    code = map_.get(message.text)
    i18n.current_locale = code
    await state.update_data({"locale": code})
    await message.answer(_("Language successfully changed!"), reply_markup=menu_btn())



