import logging
from telegram import Update, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler
from config import BOT_TOKEN
from data_manager import DataManager

# Состояния для ConversationHandler
SEARCH, REGION = range(2)

# Инициализация менеджера данных
data_manager = DataManager()

# Настройка логирования
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    welcome_text = (
        "Добро пожаловать в бот поиска товаров!\n\n"
        "Доступные команды:\n"
        "/search - поиск товаров\n"
        "/region - выбрать регион и получить контакты менеджера\n"
        "/help - справка"
    )
    await update.message.reply_text(welcome_text)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help"""
    help_text = (
        "📋 Доступные команды:\n\n"
        "/search - поиск товаров по артикулу или названию\n"
        "/region - выбрать регион для получения контактов менеджера\n"
        "/help - показать эту справку\n\n"
        "Просто введите команду и следуйте инструкциям!"
    )
    await update.message.reply_text(help_text)

async def search_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Начало процесса поиска"""
    await update.message.reply_text(
        "Введите артикул или название товара для поиска:",
        reply_markup=ReplyKeyboardRemove()
    )
    return SEARCH

async def search_products(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка поискового запроса"""
    query = update.message.text
    results = data_manager.search_products(query)

    if isinstance(results, str):
        await update.message.reply_text(results)
    else:
        response = "🔍 Результаты поиска:\n\n"
        for _, product in results.iterrows():
            response += data_manager.format_product_info(product) + "\n" + "─" * 30 + "\n"

        # Разбиваем длинные сообщения
        if len(response) > 4096:
            for i in range(0, len(response), 4096):
                await update.message.reply_text(response[i:i+4096])
        else:
            await update.message.reply_text(response)

    return ConversationHandler.END

async def region_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Начало выбора региона"""
    await update.message.reply_text(
        "Выберите ваш регион:",
        reply_markup=data_manager.get_regions_keyboard()
    )
    return REGION

async def get_region_manager(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Получение информации о менеджере региона"""
    region = update.message.text
    manager_info = data_manager.get_manager_info(region)

    await update.message.reply_text(
        manager_info,
        reply_markup=ReplyKeyboardRemove()
    )
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Отмена текущей операции"""
    await update.message.reply_text(
        "Операция отменена.",
        reply_markup=ReplyKeyboardRemove()
    )
    return ConversationHandler.END

def main():
    """Основная функция запуска бота"""
    application = Application.builder().token(BOT_TOKEN).build()

    # ConversationHandler для поиска
    search_conv = ConversationHandler(
        entry_points=[CommandHandler('search', search_start)],
        states={
            SEARCH: [MessageHandler(filters.TEXT & ~filters.COMMAND, search_products)]
        },
        fallbacks=[CommandHandler('cancel', cancel)]
    )

    # ConversationHandler для выбора региона
    region_conv = ConversationHandler(
        entry_points=[CommandHandler('region', region_start)],
        states={
            REGION: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_region_manager)]
        },
        fallbacks=[CommandHandler('cancel', cancel)]
    )

    # Добавляем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(search_conv)
    application.add_handler(region_conv)

    # Запускаем бота
    application.run_polling()

if __name__ == '__main__':
    main()