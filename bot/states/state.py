from aiogram.fsm.state import State, StatesGroup


class Registration(StatesGroup):
    pick_sources = State()
    pick_time = State()