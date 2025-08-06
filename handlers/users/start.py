from telegram.ext import CommandHandler, Filters, MessageHandler
from keyboards.default.menu_keyborad import menu_keyboard

def bot_start(update, context):
    context.bot.send_message(
        chat_id=update.effective_chat.id,
        text = f"Assalomu alaykum, {update.effective_user.first_name}!",
        reply_markup=menu_keyboard
    )

def register_handlers(dp):
    dp.add_handler(CommandHandler("start", bot_start))
    dp.add_handler(MessageHandler(Filters.text("⬅️ Orqaga"), bot_start))
    dp.add_handler(MessageHandler(Filters.text("🔙 Orqaga"), bot_start))
    