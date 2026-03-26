from aiogram.fsm.state import State, StatesGroup

class MiscStates(StatesGroup):
    waiting_for_pascal_rows = State()
    waiting_for_bubble_sort_input = State()