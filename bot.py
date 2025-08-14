import telebot

TOKEN = "ISI_TOKEN_BOT_KAMU"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Halo! Saya adalah bot meme coin dev.")

@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "Pong!")

print("Bot sedang berjalan...")
bot.infinity_polling()
