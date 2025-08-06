from telegram import KeyboardButton, ReplyKeyboardMarkup, WebAppInfo

menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛍 Buyurtma berish", web_app=WebAppInfo(url="https://kun.uz"))],
        [KeyboardButton(text="📦 Buyurtmalarim"), KeyboardButton(text="⚙️ Sozlamalar")],
        [KeyboardButton(text="ℹ️ Biz haqimizda"), KeyboardButton(text="✍️ Fikr qoldirish")]
    ],
    resize_keyboard=True,
)