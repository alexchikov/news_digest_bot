from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

buttons = [
    [
        InlineKeyboardButton(text="BBC", callback_data="bbc_pressed"),
        InlineKeyboardButton(text="Meduza.io", callback_data="meduza_pressed")
    ],
    [
        InlineKeyboardButton(text="Lenta.ru", callback_data="lenta_pressed"),
        InlineKeyboardButton(text="The Moscow Times", callback_data="mt_pressed")
    ],
    [
        InlineKeyboardButton(text="Использовать свой источник", callback_data="self_pressed")
    ],
    [
        InlineKeyboardButton(text="Подтвердить", callback_data="sources_confirmation")
    ]
]
sources_reg_markup = InlineKeyboardMarkup(inline_keyboard=buttons[:-1])
sources_reply_markup = InlineKeyboardMarkup(inline_keyboard=buttons)
