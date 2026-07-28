from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
import feedparser

# ==========================
# BOT TOKEN
# ==========================
TOKEN = "8945281837:AAHrbZYE7My7Is4_hh4ZMjE3nTzkQz9J7Qw"

# ==========================
# YOUR LINKS
# ==========================
CHANNEL_LINK = "https://t.me/hrxcryptohub"
GROUP_LINK = "https://t.me/+xwQiljjN7YpjZGM1"

# ==========================
# KEYBOARD
# ==========================
keyboard = [
    ["🚀 Latest Airdrops", "📰 Crypto News"],
    ["👥 Join Group", "📢 Join Channel"],
    ["❓ Help"]
]

reply_markup = ReplyKeyboardMarkup(
    keyboard,
    resize_keyboard=True
)

# ==========================
# START
# ==========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = """
🚀 Welcome to HRX Crypto Hub 🚀

বাংলাদেশের সেরা Crypto Community-তে স্বাগতম।

এখানে পাবেন:

✅ Latest Airdrops
📰 Crypto News
💰 Crypto Updates
🎁 New Opportunities

নিচের Button ব্যবহার করুন।
"""

    await update.message.reply_text(
        text,
        reply_markup=reply_markup
    )

# ==========================
# BUTTONS
# ==========================
async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "🚀 Latest Airdrops":

        await update.message.reply_text(
            "🚀 বর্তমানে কোনো নতুন Airdrop যোগ করা হয়নি।"
        )

    elif text == "📰 Crypto News":

        feed = feedparser.parse(
            "https://cointelegraph.com/rss"
        )

        if len(feed.entries) == 0:

            await update.message.reply_text(
                "News পাওয়া যায়নি।"
            )

            return

        msg = "📰 Latest Crypto News\n\n"

        for news in feed.entries[:5]:

            msg += f"🔹 {news.title}\n"
            msg += f"{news.link}\n\n"

        await update.message.reply_text(msg)

    elif text == "👥 Join Group":

        await update.message.reply_text(
            GROUP_LINK
        )

    elif text == "📢 Join Channel":

        await update.message.reply_text(
            CHANNEL_LINK
        )

    elif text == "❓ Help":

        await update.message.reply_text(
            "যেকোনো সমস্যার জন্য Admin-এর সাথে যোগাযোগ করুন।"
        )

    else:

        await update.message.reply_text(
            "অনুগ্রহ করে Menu Button ব্যবহার করুন।"
        )

# ==========================
# MAIN
# ==========================
def main():

    app = Application.builder().token(TOKEN).build()

    app.add_handler(
        CommandHandler(
            "start",
            start
        )
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT,
            buttons
        )
    )

    print("HRX Crypto Hub Bot Running...")

    app.run_polling()

if __name__ == "__main__":
    main()