import os
from pyrogram import Client, filters
import jdatetime
from datetime import datetime

# ---------------------------------------------------------
# دریافت اطلاعات امن از محیط (Railway)
# ---------------------------------------------------------
# اگر متغیرها نباشند، برنامه خطا نمی‌دهد (برای تست در کامپیوتر)
API_ID = int(os.environ.get("API_ID") or 12345678)
API_HASH = os.environ.get("API_HASH") or "your_api_hash_here"

# نام فایل نشست
SESSION_NAME = "my_account"

# ---------------------------------------------------------
# ایجاد کلاینت
# ---------------------------------------------------------
app = Client(
    name=SESSION_NAME,
    api_id=API_ID,
    api_hash=API_HASH
)

# ---------------------------------------------------------
# تابع تاریخ شمسی
# ---------------------------------------------------------
def get_persian_date():
    now = datetime.now()
    j_date = jdatetime.date.fromgregorian(date=now, locale='fa_IR')
    day_name = j_date.strftime("%A")
    formatted_date = f"{day_name} {j_date.year}/{j_date.month:02d}/{j_date.day:02d}"
    return formatted_date

# ---------------------------------------------------------
# هندلر اصلی: افزودن تاریخ به پیام‌های شما
# ---------------------------------------------------------
@app.on_message(filters.outgoing & filters.text)
async def add_footer(client, message):
    try:
        text = message.text
        date_str = get_persian_date()
        new_text = f"{text}\n\n📅 {date_str}"
        await message.edit(new_text)
    except Exception as e:
        print(f"Error: {e}")

print("ربات شروع شد...")
app.run()