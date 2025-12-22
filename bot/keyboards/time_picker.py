from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


buttons = [
    [
        InlineKeyboardButton(text="-60", callback_data="minus_hour"),
        InlineKeyboardButton(text="-10", callback_data="minus_minute"),
        InlineKeyboardButton(text="+10", callback_data="plus_minute"),
        InlineKeyboardButton(text="+60", callback_data="plus_hour"),
    ],
    [
        InlineKeyboardButton(text="Подтвердить", callback_data="accept_time")
    ]
]
time_markup = InlineKeyboardMarkup(inline_keyboard=buttons)