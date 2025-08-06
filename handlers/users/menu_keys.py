from telegram.ext import MessageHandler, Filters
from telegram import ReplyKeyboardMarkup, KeyboardButton
from keyboards.default.settings import settings_keyboard


def Buyurtmalar(update, context):
    update.message.reply_text("Sizda hali birorta ham buyurtma yo`q")
    
    
def Sozlamalar(update, context):
    context.bot.send_message(
        chat_id = update.effective_chat.id,
        text = "⚙️ Sozlamalar",
        reply_markup = settings_keyboard
    )
    
def BizHaqimizda(update, context):
    update.message.reply_text("shu yerda joylashganmiz")
    update.message.reply_text("Elektron pochta: abror4work@gmail.com")
    
def FikrQoldirish(update, context):
    context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="""Buyurtma berish uchun asosiy menyudagi “Buyurtma” tugmasidan foydalaning.

Biz sizning fikr-mulohazalaringizni juda qadrlaymiz! Buyurtma berganingizdan so'ng, o'z fikr va mulohazalaringizni shu yerda qoldirishingiz mumkin""",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="⬅️ Orqaga")]
            ],
            resize_keyboard=True
        )
    )
    

def register_handlers(dp):
    dp.add_handler(MessageHandler(Filters.text("📦 Buyurtmalarim"), Buyurtmalar))
    dp.add_handler(MessageHandler(Filters.text("⚙️ Sozlamalar"), Sozlamalar))
    dp.add_handler(MessageHandler(Filters.text("ℹ️ Biz haqimizda"), BizHaqimizda))
    dp.add_handler(MessageHandler(Filters.text("✍️ Fikr qoldirish"), FikrQoldirish))