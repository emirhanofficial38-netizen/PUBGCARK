import telebot
import os

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

users = {}

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    if user_id not in users:
        users[user_id] = 0
    bot.reply_to(message, "🔥 Hoşgeldin!\n\n🎮 Günlük görev için /gorev yaz.\n💰 Puanını görmek için /puan yaz.")

@bot.message_handler(commands=['gorev'])
def gorev(message):
    user_id = message.from_user.id
    
    if user_id not in users:
        users[user_id] = 0

    users[user_id] += 10
    bot.reply_to(message, f"✅ Görev tamamlandı!\n💰 Toplam Puanın: {users[user_id]}")

@bot.message_handler(commands=['puan'])
def puan(message):
    user_id = message.from_user.id
    
    if user_id in users:
        bot.reply_to(message, f"💰 Mevcut Puanın: {users[user_id]}")
    else:
        bot.reply_to(message, "Önce /start yaz.")

print("Bot çalışıyor...")
bot.polling()
