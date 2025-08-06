from telegram.ext import MessageHandler, Filters
from telegram import ReplyKeyboardMarkup, KeyboardButton
from keyboards.default.settings import settings_keyboard

    
def Number(update, context):
    context.bot.send_message(
        chat_id = update.effective_chat.id,
        text = "Iltimos, telefon raqamingizni yuboring",
        reply_markup = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Mening telefon raqamim", request_contact=True)],
                [KeyboardButton(text="⬅️ Orqaga")]
            ],
            resize_keyboard=True
        )
    )
    
def Tilni_tanlang(update, context):
    context.bot.send_message(
        chat_id = update.effective_chat.id,
        text = "Tilni tanlang",
        reply_markup = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🇺🇿 O'zbekcha"), KeyboardButton(text="🇷🇺 Русский")],
                [KeyboardButton(text="🇬🇧 English")],
                [KeyboardButton(text="⬅️ Orqaga")]
            ],
            resize_keyboard=True
        )
    )


def register_handlers(dp):
    dp.add_handler(MessageHandler(Filters.text("📞 Telefon raqamingizni o'zgartiring"), Number))
    dp.add_handler(MessageHandler(Filters.text("🌐 Tilni o'zgartirish"), Tilni_tanlang))
    