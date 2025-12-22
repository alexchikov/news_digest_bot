from aiogram import Router, types
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from bot.keyboards.sources import sources_reg_markup, sources_reply_markup
from bot.keyboards.time_picker import time_markup
from bot.scheduler.scheduler import add_news_job
from bot.states.state import Registration
from bot.cfg.config import Config


cfg = Config()
router = Router()

default_time = 12 * 60


def format_time(minutes: int) -> str:
    h = minutes // 60
    m = minutes % 60
    return f"{h:02d}:{m:02d}"


@router.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await state.clear()
    await state.set_state(Registration.pick_sources)
    await message.answer(
        "Привет! Выберите источники новостей, которые хотите получать:",
        reply_markup=sources_reg_markup
    )


@router.callback_query(
    StateFilter(Registration.pick_sources),
    lambda c: c.data.endswith("_pressed")
)
async def pick_sources(callback: CallbackQuery, state: FSMContext):
    source = callback.data.split("_")[0]
    match source:
        case "bbc":
            source = cfg.links.bbc
        case "meduza":
            source = cfg.links.meduza
        case "lenta":
            source = cfg.links.lenta
        case "mt":
            source = cfg.links.mt

    data = await state.get_data()
    current_sources = data.get("sources", [])
    if source in current_sources:
        await callback.message.answer(
            "Этот источник уже выбран, можете выбрать другой:",
            reply_markup=sources_reply_markup
        )
    else:
        current_sources.append(source)
        await state.update_data(sources=current_sources)
        await callback.message.answer(
            "Отлично! Этот источник добавлен, можете выбрать еще один:",
            reply_markup=sources_reply_markup
        )


@router.callback_query(
    StateFilter(Registration.pick_sources),
    lambda f: f.data == "sources_confirmation"
)
async def handle_sources_confirmation(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    current_sources = data.get("sources", [])
    if current_sources:
        await state.update_data(time=default_time)
        await callback.message.answer(
            text="Отлично! Ты выбрал свои источники для получения новостей\n"
                 "Теперь выбери <b>время</b>, в которое хочешь получать рассылку\n"
                 f"<b>{format_time(default_time)}</b>",
            reply_markup=time_markup,
            parse_mode="html"
        )
    else:
        await callback.message.answer(
            text="Ты не выбрал ни одного источника новостей",
            reply_markup=sources_reg_markup
        )


@router.callback_query(
    StateFilter(Registration.pick_sources),
    lambda f: f.data == "self_pressed"
)
async def handle_self_source_pressed(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer(
        text="Отлично! Ты хочешь добавить свой источник? Отправь в чат ссылку на его <b>rss-ленту</b>",
        parse_mode="html"
    )


@router.callback_query(
    StateFilter(Registration.pick_sources),
    lambda f: f.data.startswith("source_")
)
async def handle_custom_source_pressed(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer(
        text="Отлично! Ты хочешь добавить свой источник? Отправь в чат ссылку на его <b>rss-ленту</b>",
        parse_mode="html"
    )


@router.callback_query(
    StateFilter(Registration.pick_sources),
    lambda c: c.data in {"minus_hour", "minus_minute", "plus_minute", "plus_hour"}
)
async def handle_time_change(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    current_time = data.get("time", default_time)

    match callback.data:
        case "minus_hour":
            current_time -= 60
        case "minus_minute":
            current_time -= 10
        case "plus_minute":
            current_time += 10
        case "plus_hour":
            current_time += 60

    current_time %= 24 * 60
    await state.update_data(time=current_time)

    await callback.message.edit_text(
        text="Отлично! Ты выбрал свои источники для получения новостей\n"
             "Теперь выбери <b>время</b>, в которое хочешь получать рассылку\n"
             f"<b>{format_time(current_time)}</b>",
        reply_markup=time_markup,
        parse_mode="html"
    )

    await callback.answer()


@router.callback_query(
    StateFilter(Registration.pick_sources),
    lambda c: c.data == "accept_time"
)
async def handle_time_accept(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()

    time_minutes = data.get("time", default_time)
    sources = data.get("sources", [])

    hour = time_minutes // 60
    minute = time_minutes % 60

    add_news_job(
        user_id=callback.from_user.id,
        hour=hour,
        minute=minute,
        sources=sources,
    )

    await callback.message.answer(
        f"Время рассылки установлено на <b>{format_time(time_minutes)}</b>",
        parse_mode="html"
    )

    await callback.answer()
