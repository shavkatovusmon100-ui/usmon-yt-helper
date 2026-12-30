import asyncio
import os
import aiohttp

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

MENU = (
    "Usmon YT Helper tayyor!\n\n"
    "/idea - Vlog, eFootball yoki Payback 3 g'oyasi\n"
    "/pack - Sarlavha, muqova va tavsif shabloni\n"
    "/stream - Strim oldidan checklist\n"
    "/report - Kunlik qisqa hisobot"
)

async def send_message(session, chat_id, text):
    async with session.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": text}) as resp:
        await resp.text()

async def handle_update(session, upd):
    msg = upd.get("message") or {}
    chat_id = (msg.get("chat") or {}).get("id")
    text = (msg.get("text") or "").strip()
    if not chat_id:
        return

    if text.startswith("/start"):
        await send_message(session, chat_id, MENU)
    elif text.startswith("/idea"):
        await send_message(
            session,
            chat_id,
            "G'oyalar:\n1. eFootball: 1 ta taktika bilan 3 o'yin\n2. Payback 3: eng qiyin missiya\n3. Texnikum + strim ortidagi 1 kun (vlog)",
        )
    elif text.startswith("/pack"):
        await send_message(
            session,
            chat_id,
            "Paket shabloni:\n- Sarlavha: 60 belgidan kam, raqam/natija bilan\n- Muqova: 2-3 so'z + katta kontrast\n- Tavsif: 1-qator hook + vaqt kodlari",
        )
    elif text.startswith("/stream"):
        await send_message(
            session,
            chat_id,
            "Strim checklist:\n- Internet/ping tekshirildi\n- Ovoz va mikrofon balansi\n- Alertlar (StreamElements) test qilindi\n- Sarlavha va kategoriya to'g'ri",
        )
    elif text.startswith("/report"):
        await send_message(
            session,
            chat_id,
            "Kunlik hisobot:\n- Fokus: 1 ta asosiy video yoki strim\n- Qisqa klip: 1-2 dona Shorts/Reels\n- Keyingi qadam: muqova A/B tekshiruvi",
        )
    else:
        await send_message(session, chat_id, MENU)

async def main():
    offset = None
    async with aiohttp.ClientSession() as session:
        while True:
            params = {"timeout": 30}
            if offset is not None:
                params["offset"] = offset
            try:
                async with session.get(f"{API}/getUpdates", params=params, timeout=aiohttp.ClientTimeout(total=40)) as resp:
                    data = await resp.json()
                for upd in data.get("result", []):
                    offset = upd["update_id"] + 1
                    await handle_update(session, upd)
            except Exception as e:
                print("Polling error:", e)
                await asyncio.sleep(3)

if __name__ == "__main__":
    asyncio.run(main())
    
