import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
import funksiyalar
from mystates import Cancel_buttons, AdminMessageState, UserMessageState
from aiogram import F


dp = Dispatcher()
TOKEN = "8493583551:AAHRYIz97AEeHdOa7SIs-wMZjCzaGHSpeSo"


async def main():
    dp.startup.register(funksiyalar.bot_ishga_tushganda)
    dp.message.register(funksiyalar.start_bosganda, CommandStart())
    dp.message.register(funksiyalar.send_message_to_admin, F.text == "Adminga xabar yuborish")
    dp.message.register(funksiyalar.action, AdminMessageState.message)
    dp.message.register(funksiyalar.send_message_to_user, F.text=="Userga xabar yuborish")
    dp.message.register(funksiyalar.input_chat_id, UserMessageState.chat_id)
    dp.message.register(funksiyalar.input_message, UserMessageState.message)
    # dp.message.register(funksiyalar.knopkalarni_yoqotish, Cancel_buttons.cancel)
    dp.message.register(funksiyalar.birinchi_tugma, F.text=="1-tugma")
    dp.message.register(funksiyalar.dollar_kursi, F.text=="dollar kursi")
    dp.shutdown.register(funksiyalar.bot_toxtaganda)
    bot = Bot(token= TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


asyncio.run(main())