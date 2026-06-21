import telebot
import requests

bot = telebot.TeleBot('8807663012:AAFTScq7OHjVbj9BT9DQZNH4lgCV6Y2dQIY')

API_KEY = "1a5f9099"

waiting_users = {}

@bot.message_handler(commands=["start"])
def start(message):

    markup = telebot.types.InlineKeyboardMarkup()

    btn1 = telebot.types.InlineKeyboardButton("🔎 پیدا کردن فیلم", callback_data="search_movie")
    btn2 = telebot.types.InlineKeyboardButton("🌟 لیست پیشنهادی", callback_data="top_movies")
    markup.add(btn1, btn2)

    bot.send_message(message.chat.id,"🎞️ یک گزینه رو انتخاب کن:", reply_markup=markup)


@bot.callback_query_handler(func=lambda c:True)
def callback(call):

    if call.data == "search_movie":
        waiting_users[call.from_user.id] = True
        
        bot.send_message(call.message.chat.id,"📝 اسم فیلم رو بفرست:")

    elif call.data == "top_movies":
        bot.send_message(call.message.chat.id,"""🌟 ۱۰ فیلم پیشنهادی

1. The Shawshank Redemption
2. The Godfather
3. The Dark Knight
4. Interstellar
5. Fight Club
6. Inception
7. Forrest Gump
8. Pulp Fiction
9. Schindler's List
10. The Matrix""")

    bot.answer_callback_query(call.id)


@bot.message_handler(func=lambda m:True)
def movie(message):

    user_id = message.from_user.id

    if user_id in waiting_users:

        movie_name = message.text

        url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"
        data = requests.get(url).json()

        if data["Response"] == "True":

            text = f"""
🎬 عنوان: {data['Title']}
📊 امتیاز IMDb: {data['imdbRating']}
🎥 سازنده: {data['Director']}
👤 بازیگران: {data['Actors']}
🏷️ سبک: {data['Genre']}
"""

            bot.send_message(message.chat.id, text)

        else:
            bot.send_message(message.chat.id,"⛔ چیزی پیدا نشد!")

        del waiting_users[user_id]


print("Bot Started...")
bot.infinity_polling()