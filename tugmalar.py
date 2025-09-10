from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

asosiy_menu_tugmalari = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="1-tugma"),
            KeyboardButton(text="2-tugma")

        ],
        [
            KeyboardButton(text="Adminga xabar yuborish")
        ],
        [
            KeyboardButton(text="Userga xabar yuborish"),
            KeyboardButton(text="5-tugma"),
            KeyboardButton(text="dollar kursi")
        ],
        [
            KeyboardButton(text="Telefon raqamni yuborish", request_contact=True),
            KeyboardButton(text="Joylashuvni yuborish", request_location=True)
        ]
    ],
    resize_keyboard=True,
    is_persistent=True,
    one_time_keyboard=True,
    input_field_placeholder='Shu tugmachalardan birini tanlang :)'
)





