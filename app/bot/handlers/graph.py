from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.bot.keyboards.graph_menu import get_graph_menu
from app.bot.keyboards.main_menu import get_main_menu
from app.bot.states.graph_states import GraphStates
from app.db.session import SessionLocal
from app.services.graph_service import GraphService
from app.services.history_service import HistoryService

router = Router()


@router.message(F.text == "Графы")
async def graph_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Раздел графов. Выбери операцию:",
        reply_markup=get_graph_menu(),
    )


# --- BFS ---
@router.message(F.text == "BFS")
async def ask_bfs_graph(message: Message, state: FSMContext):
    await state.set_state(GraphStates.waiting_for_bfs_graph)
    await message.answer(
        "Введи список смежности:\n"
        "A:B,C\n"
        "B:D\n"
        "C:D\n"
        "D:"
    )


@router.message(GraphStates.waiting_for_bfs_graph)
async def ask_bfs_start(message: Message, state: FSMContext):
    await state.update_data(graph_text=message.text)
    await state.set_state(GraphStates.waiting_for_bfs_start)
    await message.answer("Введи стартовую вершину:")


@router.message(GraphStates.waiting_for_bfs_start)
async def handle_bfs(message: Message, state: FSMContext):
    data = await state.get_data()
    graph_text = data["graph_text"]
    start = message.text.strip()

    service = GraphService()
    try:
        result = service.run_bfs(graph_text, start)
    except ValueError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="graph",
            operation="bfs",
            input_data=f"{graph_text}\nstart={start}",
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())


# --- DFS ---
@router.message(F.text == "DFS")
async def ask_dfs_graph(message: Message, state: FSMContext):
    await state.set_state(GraphStates.waiting_for_dfs_graph)
    await message.answer(
        "Введи список смежности (как для BFS):\n"
        "A:B,C\n"
        "B:D\n"
        "C:D\n"
        "D:"
    )


@router.message(GraphStates.waiting_for_dfs_graph)
async def ask_dfs_start(message: Message, state: FSMContext):
    await state.update_data(graph_text=message.text)
    await state.set_state(GraphStates.waiting_for_dfs_start)
    await message.answer("Введи стартовую вершину:")


@router.message(GraphStates.waiting_for_dfs_start)
async def handle_dfs(message: Message, state: FSMContext):
    data = await state.get_data()
    graph_text = data["graph_text"]
    start = message.text.strip()

    service = GraphService()
    try:
        result = service.run_dfs(graph_text, start)
    except ValueError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="graph",
            operation="dfs",
            input_data=f"{graph_text}\nstart={start}",
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())


# --- Adjacency matrix ---
@router.message(F.text == "Матрица смежности")
async def ask_adj_matrix(message: Message, state: FSMContext):
    await state.set_state(GraphStates.waiting_for_adj_matrix_graph)
    await message.answer(
        "Введи список смежности, я построю матрицу:\n"
        "A:B,C\n"
        "B:D\n"
        "C:D\n"
        "D:"
    )


@router.message(GraphStates.waiting_for_adj_matrix_graph)
async def handle_adj_matrix(message: Message, state: FSMContext):
    service = GraphService()
    graph_text = message.text

    try:
        result = service.get_adjacency_matrix(graph_text)
    except ValueError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="graph",
            operation="adjacency_matrix",
            input_data=graph_text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())

# --- Incidence matrix ---
@router.message(F.text == "Матрица инцидентности")
async def ask_incidence_matrix(message: Message, state: FSMContext):
    await state.set_state(GraphStates.waiting_for_incidence_matrix_graph)
    await message.answer(
        "Введи список смежности, построю матрицу инцидентности:\n"
        "A:B,C\n"
        "B:D\n"
        "C:D\n"
        "D:"
    )

@router.message(F.text == "Пошаговый пример (Графы)")
async def graph_example(message: Message, state: FSMContext):
    await state.clear()
    text = (
        "Пошаговый пример (графы)\n"
        "Граф (список смежности):\n"
        "A:B,C\nB:D\nC:D\nD:\n"
        "BFS от A:\n"
        "  Очередь: [A] → посещаем A → добавляем B,C → Очередь: [B,C]\n"
        "  Берём B → добавляем D → Очередь: [C,D]\n"
        "  Берём C → D уже в очереди → Очередь: [D]\n"
        "  Берём D → конец. Порядок: A, B, C, D\n"
        "DFS от A:\n"
        "  A → B → D (нет соседей) → назад → C → (D уже был) → конец. Порядок: A, B, D, C\n"
        "Дейкстра (пример):\n"
        "  Рёбра: A B 4; B C 2; A C 5. Старт A\n"
        "  dist(A)=0; dist(B)=4; dist(C)=5\n"
        "  Рассматриваем B: dist(C) min(5, 4+2)=6 ⇒ остаётся 5\n"
        "  Итог: A=0, B=4, C=5"
    )
    await message.answer(text, reply_markup=get_graph_menu())


@router.message(GraphStates.waiting_for_incidence_matrix_graph)
async def handle_incidence_matrix(message: Message, state: FSMContext):
    service = GraphService()
    graph_text = message.text

    try:
        result = service.get_incidence_matrix(graph_text)
    except ValueError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="graph",
            operation="incidence_matrix",
            input_data=graph_text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())


# --- Dijkstra ---
@router.message(F.text == "Дейкстра")
async def ask_dijkstra_graph(message: Message, state: FSMContext):
    await state.set_state(GraphStates.waiting_for_dijkstra_graph)
    await message.answer(
        "Введи список ребер с весами через пробел:\n"
        "A B 4\n"
        "B C 2\n"
        "A C 5"
    )


@router.message(GraphStates.waiting_for_dijkstra_graph)
async def ask_dijkstra_start(message: Message, state: FSMContext):
    await state.update_data(weighted_graph_text=message.text)
    await state.set_state(GraphStates.waiting_for_dijkstra_start)
    await message.answer("Введи стартовую вершину:")


@router.message(GraphStates.waiting_for_dijkstra_start)
async def handle_dijkstra(message: Message, state: FSMContext):
    data = await state.get_data()
    graph_text = data["weighted_graph_text"]
    start = message.text.strip()

    service = GraphService()
    try:
        result = service.run_dijkstra(graph_text, start)
    except ValueError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="graph",
            operation="dijkstra",
            input_data=f"{graph_text}\nstart={start}",
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())
