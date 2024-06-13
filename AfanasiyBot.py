import dotenv
import os
import telebot
from telebot import types
import gspread
from oauth2client.service_account import ServiceAccountCredentials

dotenv.load_dotenv('.env')
bot = telebot.TeleBot(os.getenv('BOT_TOKEN'))

scope = ('https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive')
credentials = ServiceAccountCredentials.from_json_keyfile_name('afanasiy-53d0fb279d07.json', scope)
client = gspread.authorize(credentials)


def create_text_document_from_sheet(List, output_file_name='Полная_инвентаризация.txt'):
    try:
        sheet = client.open('INVENI').worksheet(List)
        rows = sheet.get_all_values()
        text = '\n'.join(['\t'.join(row) for row in rows])
        with open(output_file_name, 'w', encoding='utf-8') as file:
            file.write(text)
        return text
    except Exception as e:
        print("Произошла ошибка:", e)
        return None


def create_text_document_from_sheet2(List2, output_file_name='Инвентаризация за этот месяц.txt'):
    try:
        sheet = client.open('INVENI').worksheet(List2)
        rows = sheet.get_all_values()
        text = '\n'.join(['\t'.join(row) for row in rows])
        with open(output_file_name, 'w', encoding='utf-8') as file:
            file.write(text)
    except gspread.exceptions.SpreadsheetNotFound:
        print("Google таблица не найдена")
    except gspread.exceptions.WorksheetNotFound:
        print("Лист Google таблицы не найден")
    except Exception as e:
        print("Произошла ошибка:", e)


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup()
    btn1 = types.KeyboardButton('Полная Инвентаризация')
    btn2 = types.KeyboardButton('Инвентаризация за последний месяц')
    markup.row(btn1, btn2)
    bot.send_message(message.chat.id, 'Выберите действие:', reply_markup=markup)
    bot.register_next_step_handler(message, on_click_main)


def handle_create_doc(message):
    try:
        create_text_document_from_sheet('List')
        with open('Полная_инвентаризация.txt', 'rb') as document:
            message_with_doc = bot.send_document(message.chat.id, document)
            bot.send_message(message.chat.id, f'File id: {message_with_doc.document.file_id}')
    except Exception as e:
        bot.reply_to(message, "Произошла ошибка при создании документа.")
        print(f"Произошла ошибка при создании документа: {e}")
    bot.register_next_step_handler(message, on_click_main)


def handle_create_doc2(message):
    try:
        create_text_document_from_sheet2('List2')
        with open('Инвентаризация за этот месяц.txt', 'rb') as document:
            message_with_doc = bot.send_document(message.chat.id, document)
            bot.send_message(message.chat.id, f'File id: {message_with_doc.document.file_id}')
    except Exception as e:
        bot.reply_to(message, "Произошла ошибка при создании документа.")
        print("Произошла ошибка при отправке документа:", e)
    bot.register_next_step_handler(message, on_click_main)


def on_click_main(message):
    if message.text == 'Полная Инвентаризация':
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('Инвентаризация', callback_data='inventory_full'))
        bot.reply_to(message, 'Инвентаризация на данный момент:', reply_markup=markup)
        bot.register_next_step_handler(message, on_click_main)
    elif message.text == 'Инвентаризация за последний месяц':
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('Инвентаризация', callback_data='inventory_month'))
        bot.reply_to(message, 'Инвентаризация за последний месяц', reply_markup=markup)
        bot.register_next_step_handler(message, on_click_main)


@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == 'inventory_full':
        handle_create_doc(call.message)
    elif call.data == 'inventory_month':
        handle_create_doc2(call.message)


if __name__ == '__main__':
    bot.infinity_polling()
