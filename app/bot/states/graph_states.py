from aiogram.fsm.state import State, StatesGroup

class GraphStates(StatesGroup):
    waiting_for_bfs_graph = State()
    waiting_for_bfs_start = State()

    waiting_for_dfs_graph = State()
    waiting_for_dfs_start = State()

    waiting_for_adj_matrix_graph = State()
    waiting_for_incidence_matrix_graph = State()

    waiting_for_dijkstra_graph = State()
    waiting_for_dijkstra_start = State()
