from aiogram.fsm.state import StatesGroup, State


class UserState(StatesGroup):
    fullname = State()
    age = State()
    location = State()
    phone_number = State()




