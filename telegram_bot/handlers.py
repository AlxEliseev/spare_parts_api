from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from client import SPAPIClient
from callbacks import PartClickCallback
import keyboards as kbs
import models

router = Router()


@router.callback_query(PartClickCallback.filter(F.action == "search"))
async def handle_search_item(
    callback: CallbackQuery,
    callback_data: PartClickCallback,
    api_client: SPAPIClient
    ):
    item_text = await api_client.get_item_analogs(item_id=callback_data.part_id)
    item: models.SparePartDTO = models.SparePartDTO.model_validate_json(item_text)
    await callback.message.answer(f"ВОТ ИНФОРМАЦИЯ О ЗАПЧАСТИ:")
    await callback.message.answer(item.telegram_text)
    await callback.answer()
    


@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Привет! Я бот по поиску запасных частей ГПА.")
    await message.answer(f"Напиши наименование или чертёж запасной части.")


@router.message()
async def message_handler(message: Message, api_client: SPAPIClient) -> None:
    await message.answer(text=f"{'-' * 50}\nВыполняю поиск информации...\n")
    result_text = await api_client.search_items(message.text)
    items = models.PartsListDTO.model_validate_json(result_text)
    kb = kbs.build_parts_list_keyboard(items)
    await message.answer(
        text="РЕЗУЛЬТАТЫ ПОИСКА:", 
        reply_markup=kb
        )
    await message.answer(text=f"{'-' * 50}\nВыберете запчасть по которой требуется информация.\n")

