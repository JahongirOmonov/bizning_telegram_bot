from aiogram.fsm.state import State, StatesGroup

class Cancel_buttons(StatesGroup):
    cancel = State()


class AdminMessageState(StatesGroup):
    message = State()


class UserMessageState(StatesGroup):
    chat_id = State()
    message = State()
