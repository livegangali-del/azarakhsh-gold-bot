import os
import re
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
STRING_SESSION = os.environ["STRING_SESSION"]

SOURCE_CHANNEL = "@etjmir"
TARGET_CHANNEL = "@azarakhsh_gallery"

client = TelegramClient(StringSession(STRING_SESSION), API_ID, API_HASH)


def parse_gold_message(text: str) -> str | None:
    if not text:
        return None

    # بررسی و استخراج قیمت گرم طلای 18 عیار
    price_match = re.search(
        r"گرم\s*[‌\s]*طلای\s*[18۱۸]\s*عیار\s*[:：]?\s*([\d,٬]+)",
        text,
    )
    if not price_match:
        return None

    price = price_match.group(1).replace("٬", ",")

    # استخراج تاریخ (مثل: 05 آذر 1405) و ساعت (مثل: 17:20)
    date_match = re.search(r"([۰-۹0-9]{1,2}\s+\S+\s+[۰-۹0-9]{4})", text)
    time_match = re.search(r"([۰-۹0-9]{1,2}:[۰-۹0-9]{2})", text)

    date_str = date_match.group(1).strip() if date_match else "نامشخص"
    time_str = time_match.group(1).strip() if time_match else "نامشخص"

    # الگوی اختصاصی گالری آذرخش
    output = (
        "✦ 𝐀𝐙𝐀𝐑𝐀𝐊𝐇𝐒𝐇 𝐆𝐀𝐋𝐋𝐄𝐑𝐘 ✦\n"
        "              گالری آذرخش\n\n"
        f"✧ طلای ۱۸ عیار: **{price} تومان**\n\n"
        f"📅 {date_str}  |  ⏰ {time_str}\n\n"
        "#نرخ‌روزطــلانقــره‌وسکــه‌مشـهدمقــدس\n\n"
        "🔗 https://t.me/azarakhsh_gallery"
    )
    return output


@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    formatted = parse_gold_message(event.raw_text)
    if formatted:
        await client.send_message(TARGET_CHANNEL, formatted)


async def main():
    await client.start()
    print("منشی گالری آذرخش روشن شد...")
    await client.run_until_disconnected()


if __name__ == "__main__":
    client.loop.run_until_complete(main())
