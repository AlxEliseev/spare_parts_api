from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from callbacks import PartClickCallback
import models

def build_parts_list_keyboard(parts_list: models.PartsListDTO) ->  InlineKeyboardMarkup:
    parts_list_keyboard = InlineKeyboardBuilder()

    for part in parts_list.items:

        parts_list_keyboard.button(
            text = f"{part.name} {part.item_no}",
            callback_data=PartClickCallback(
                part_id=part.id,
                action="search")
        )

    parts_list_keyboard.adjust(1) 
    
    return parts_list_keyboard.as_markup()