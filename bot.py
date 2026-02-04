import telebot
import os

TOKEN = "8377688247:AAHCna7AqKUUpB-R29FKWw-Cpk8oaNziBpc"
bot = telebot.TeleBot(os.getenv("8377688247:AAHCna7AqKUUpB-R29FKWw-Cpk8oaNziBpc"))


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! 👋\n"
        "Напиши день недели:\n"
        "понедельник, вторник, среда, четверг, пятница\n"
        "или напиши week — чтобы увидеть всё расписание"
    )


@bot.message_handler(content_types=['text'])
def schedule(message):
    x = message.text.lower()

    if x == "понедельник":
        bot.send_message(message.chat.id,
            "РАСПИСАНИЕ:\n"
            "РАЗГОВОРЫ О ВАЖНОМ\n"
            "МАТЕМАТИКА\n"
            "РУССКИЙ ЯЗЫК\n"
            "ФИЗ-РА\n"
            "ЛИТЕРАТУРА\n"
            "ИЗО"
        )

    elif x == "вторник":
        bot.send_message(message.chat.id,
            "РАСПИСАНИЕ:\n"
            "МАТЕМАТИКА\n"
            "РУССКИЙ ЯЗЫК\n"
            "АНГЛИЙСКИЙ ЯЗЫК\n"
            "МУЗЫКА\n"
            "ИСТОРИЯ\n"
            "БИОЛОГИЯ"
        )

    elif x == "среда":
        bot.send_message(message.chat.id,
            "РАСПИСАНИЕ:\n"
            "РУССКИЙ ЯЗЫК\n"
            "МАТЕМАТИКА\n"
            "КЛАССНЫЙ ЧАС\n"
            "АНГЛИЙСКИЙ ЯЗЫК\n"
            "МАРИЙСКИЙ ЯЗЫК\n"
            "ИСТОРИЯ"
        )

    elif x == "четверг":
        bot.send_message(message.chat.id,
            "РАСПИСАНИЕ:\n"
            "МАТЕМАТИКА\n"
            "ГЕОГРАФИЯ\n"
            "РУССКИЙ ЯЗЫК\n"
            "ИСТОРИЯ\n"
            "ЛИТЕРАТУРА\n"
            "ФИЗ-РА"
        )

    elif x == "пятница":
        bot.send_message(message.chat.id,
            "РАСПИСАНИЕ:\n"
            "МАТЕМАТИКА\n"
            "ЛИТЕРАТУРА\n"
            "ТРУД\n"
            "ТРУД\n"
            "АНГЛИЙСКИЙ ЯЗЫК\n"
            "РУССКИЙ ЯЗЫК"
        )

    elif x == "week":
        bot.send_message(message.chat.id,
            "РАСПИСАНИЕ НА НЕДЕЛЮ:\n\n"
            "ПОНЕДЕЛЬНИК:\n"
            "РАЗГОВОРЫ О ВАЖНОМ, МАТЕМАТИКА, РУССКИЙ ЯЗЫК, ФИЗ-РА, ЛИТЕРАТУРА, ИЗО\n\n"
            "ВТОРНИК:\n"
            "МАТЕМАТИКА, РУССКИЙ ЯЗЫК, АНГЛИЙСКИЙ ЯЗЫК, МУЗЫКА, ИСТОРИЯ, БИОЛОГИЯ\n\n"
            "СРЕДА:\n"
            "РУССКИЙ ЯЗЫК, МАТЕМАТИКА, КЛАССНЫЙ ЧАС, АНГЛИЙСКИЙ ЯЗЫК, МАРИЙСКИЙ ЯЗЫК, ИСТОРИЯ\n\n"
            "ЧЕТВЕРГ:\n"
            "МАТЕМАТИКА, ГЕОГРАФИЯ, РУССКИЙ ЯЗЫК, ИСТОРИЯ, ЛИТЕРАТУРА, ФИЗ-РА\n\n"
            "ПЯТНИЦА:\n"
            "МАТЕМАТИКА, ЛИТЕРАТУРА, ТРУД, ТРУД, АНГЛИЙСКИЙ ЯЗЫК, РУССКИЙ ЯЗЫК"
        )

    else:
        bot.send_message(
            message.chat.id,
            "Я не понял 😅\n"
            "Напиши день недели или команду /start"
        )


bot.polling()
