from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field
from aiogram import html


TG_FIELD_NAMES = {
    "id": "ID",
    "name": "Наименование",
    "item_no": "Обозначение",
    "specification": "ГОСТ, ТУ",
    "full_name": "Полное наименование",
    "original_id": "ID оригинала",
    "manufacturer_id": "ID производителя",
    "item_type": "Тип запчасти",
    "item_relation_type": "Оригинал/аналог",
    "manufacturer": "Производитель",
    "original": "Оригинал",
    "analogs": "Аналоги",
}

class SparePartDTO(BaseModel):
    id: int
    name: str
    item_no: str
    specification: str | None = None
    full_name: str | None = None
    original_id: int | None = None
    manufacturer_id: int | None = None
    item_type: str | None = None
    item_relation_type: str | None = None
    manufacturer: str | None = None
    original: Annotated["SparePartDTO", Field(default=None)] | None = None
    analogs: Annotated[list["SparePartDTO"], Field(default=None)] = None

    model_config = ConfigDict(from_attributes=True)


    @property
    def telegram_text(self):
        text = f"⚙️ <b>{html.quote(self.name)} {html.quote(self.item_no)}</b>\n"
        # вывод всех полей
        # for field_name in self.__class__.model_fields:
        #     field_value = getattr(self, field_name)
        #     if field_value is not None and field_value != "" and field_name in TG_FIELD_NAMES:
        #         text += f"🔹 <b>{TG_FIELD_NAMES[field_name]}:</b> {html.quote(str(field_value))}\n"

        text += (
                f"🔹 <b>{TG_FIELD_NAMES['original']}:</b> "
                f"{html.quote(self.original.name)} <code>{html.quote(self.original.item_no)}</code>\n"
        )

        text += f"🔹 <b>{TG_FIELD_NAMES["analogs"]}:</b> \n"
        for item in self.analogs:
            text += f"&#8195; {html.quote(item.name)} <code>{html.quote(item.item_no)}</code>\n"
            
        return text

class PartsListDTO(BaseModel):
    items: list[SparePartDTO]

    model_config = ConfigDict(from_attributes=True)

