import telebot
from telebot import types
token = '8405224724:AAE1l9xS8Qi8wdROLQcQxPUe2s5B1Ml10UQ'
bot = telebot.TeleBot(token=token)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    button = types.InlineKeyboardButton(text='Count factorial', callback_data='factorial')
    markup.add(button)
    bot.send_message(message.chat.id, text='Click to process', reply_markup=markup)

@bot.callback_query_handler(func=lambda message: True)
def callback(call):
    bot.send_message(call.message.chat.id, text='Enter number')
    bot.register_next_step_handler(call.message, solve)

def solve(message):
    factorial = 1
    try:
        if int(message.text) >= 1:
            for i in range(1, int(message.text) + 1):
                factorial *= i
            bot.send_message(message.chat.id, f'!{message.text} = {factorial}')
        else:
            bot.send_message(message.chat.id, f'Number must be natual')
            start(message)
    except ValueError:
        bot.send_message(message.chat.id, f'Number must be natual')
        start(message)

if __name__ == '__main__':
    bot.polling(non_stop=True)