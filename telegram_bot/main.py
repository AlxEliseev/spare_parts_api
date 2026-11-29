import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.telegram import TelegramAPIServer
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.default import DefaultBotProperties
from aiohttp_socks import ProxyConnector
from config import bot_settings
from handlers import router
from client import SPAPIClient


async def main():
    # proxy settings
    # выключаем туннелирование, включаем системный прокси
    # для продакшена не требуется
    HAPP_PROXY_URL = "socks5://127.0.0.1:10808"
    bot_session = AiohttpSession(proxy=HAPP_PROXY_URL)

    bot = Bot(
        token=bot_settings.BOT_TOKEN.get_secret_value(),
        default=DefaultBotProperties(parse_mode="HTML"),
        session=bot_session
        )
    dp = Dispatcher()
    dp.include_router(router)

    api_client = SPAPIClient(bot_settings.API_URL)
    await api_client.start()

    dp["api_client"] = api_client

    try:
        await dp.start_polling(bot)
    finally:
        await api_client.close()
        await bot.session.close()



if __name__ == "__main__":
    print("")
    print("BOT STARTED!")
    asyncio.run(main())