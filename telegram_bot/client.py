import aiohttp
import logging

logging.basicConfig(level=logging.INFO)


async def on_request_start(session, trace_config_ctx, params):
    logging.info(f"===> УХОДЯЩИЙ ЗАПРОС: {params.method} {params.url}")

class SPAPIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = None

    async def start(self):
        trace_config = aiohttp.TraceConfig()
        trace_config.on_request_start.append(on_request_start)
        self.session = aiohttp.ClientSession(
            trace_configs=[trace_config],
            trust_env=False
            )

    async def search_items(self, query: str) -> str:
        url = f"{self.base_url}api/items/search"
        async with self.session.get(url, params={"search_text": query}, timeout=5) as resp:
            return await resp.text()

    async def get_item(self, item_id: int) -> str:
        url = f"{self.base_url}api/items/{item_id}"
        async with self.session.get(url, timeout=5) as resp:
            return await resp.text()

    async def get_item_analogs(self, item_id: int) -> str:
        url = f"{self.base_url}api/items/{item_id}/analogs"
        async with self.session.get(url, timeout=5) as resp:
            return await resp.text()

    async def close(self):
        if self.session:
            await self.session.close()


