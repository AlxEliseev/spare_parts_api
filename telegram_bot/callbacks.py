from aiogram.filters.callback_data import CallbackData


class PartClickCallback(CallbackData, prefix="part_click"):
    part_id: int
    action: str