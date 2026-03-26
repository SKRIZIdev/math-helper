from aiogram.fsm.state import State, StatesGroup

class BooleanStates(StatesGroup):
    waiting_for_truth_table_expression = State()
    waiting_for_sdnf_sknf_expression = State()
    waiting_for_simplify_expression = State()
    waiting_for_karnaugh_expression = State()
    waiting_for_quine_expression = State()
    waiting_for_zhegalkin_expression = State()
