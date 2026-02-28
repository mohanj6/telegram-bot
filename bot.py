import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Get token from Railway environment variable
TOKEN = os.getenv("TOKEN")

# Store teams per chat
teams_data = {}

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Spin Order Bot Started!\n\n"
        "Use:\n"
        "/addteam TEAMNAME\n"
        "/startorder"
    )

# /addteam command
async def addteam(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    if len(context.args) == 0:
        await update.message.reply_text("❌ Please provide a team name.\nExample: /addteam MI")
        return

    team_name = " ".join(context.args)

    if chat_id not in teams_data:
        teams_data[chat_id] = []

    teams_data[chat_id].append(team_name)

    await update.message.reply_text(f"✅ Team '{team_name}' added successfully!")

# /startorder command
async def startorder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    if chat_id not in teams_data or len(teams_data[chat_id]) < 2:
        await update.message.reply_text("❌ Add at least 2 teams first using /addteam")
        return

    selected_team = random.choice(teams_data[chat_id])

    await update.message.reply_text(
        f"🎡 Spinning...\n\n🏆 Selected Team: {selected_team}"
    )

# Main function
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("addteam", addteam))
    app.add_handler(CommandHandler("startorder", startorder))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
