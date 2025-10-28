from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

API_ID = 25548963
API_HASH = "6109cab58a93a8507340979f2e6e7c61"
BOT_TOKEN = "8311011325:AAHTH6aH4h4BHXQ_5xR1bO22h3WFXw2fv2s"
GROUP_ID = -1003140130527  # আপনার গ্রুপ ID

bot = Client("force-join-bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@bot.on_message(filters.command("start"))
async def start(client, message):
    user_id = message.from_user.id

    try:
        member = await client.get_chat_member(GROUP_ID, user_id)

        if member.status in ["member", "administrator", "creator"]:
            await message.reply("✅ ধন্যবাদ! আপনি গ্রুপে আছেন। এখন আপনি Bot ব্যবহার করতে পারবেন 😊")
        else:
            raise

    except:
        await message.reply(
            "⚠️ প্রথমে আমাদের গ্রুপে Join দিন 👇",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ Join Group ✅", url="https://t.me/+HuhiRceQX7RmNTA1")],
                [InlineKeyboardButton("🔄 Check Again", callback_data="check")]
            ])
        )

@bot.on_callback_query(filters.regex("check"))
async def recheck(client, callback_query):
    user_id = callback_query.from_user.id

    try:
        member = await client.get_chat_member(GROUP_ID, user_id)

        if member.status in ["member", "administrator", "creator"]:
            await callback_query.message.edit_text("✅ Verified! এখন আপনি Bot ব্যবহার করতে পারবেন 😎")
        else:
            raise

    except:
        await callback_query.answer("🚫 আপনি এখনো Join দেননি!", show_alert=True)

bot.run()