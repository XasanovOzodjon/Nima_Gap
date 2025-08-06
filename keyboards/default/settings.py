from telegram import ReplyKeyboardMarkup, KeyboardButton

settings_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🌐 Tilni o'zgartirish")],
        [KeyboardButton(text="📞 Telefon raqamingizni o'zgartiring")],
        [KeyboardButton(text="🔙 Orqaga")],

    ],
    resize_keyboard=True
)