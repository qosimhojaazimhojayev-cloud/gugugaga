import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.storage.memory import MemoryStorage

aaa = "8126100926:AAG7ayoLeDMj5Lnm4c9w5sSyz-4Gh2w7qWM"
bot = Bot(token=aaa)
dp = Dispatcher(storage=MemoryStorage())

menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="royhatdan otish", callback_data="register")]
    ]
)

class Register(StatesGroup):
    full_name = State()
    birth_date = State()
    phone = State()
    email = State()
    username = State()
    password = State()
    photo = State()

@dp.message(CommandStart())
async def start(msg: Message):
    await msg.answer("assalomu alaykum mars space oqishiga royxatdan oting", reply_markup=menu)

@dp.callback_query(F.data == "register")
async def begin(call: CallbackQuery, state: FSMContext):
    await call.message.answer("toliq ismingizni kiriting:")
    await state.set_state(Register.full_name)
    await call.answer()

@dp.message(Register.full_name)
async def get_name(msg: Message, state: FSMContext):
    await state.update_data(full_name=msg.text)
    await msg.answer("tugilgan sanangizni kiriting:")
    await state.set_state(Register.birth_date)

@dp.message(Register.birth_date)
async def get_birth(msg: Message, state: FSMContext):
    await state.update_data(birth_date=msg.text)
    await msg.answer("telefon raqamingizni kiriting:")
    await state.set_state(Register.phone)

@dp.message(Register.phone)
async def get_phone(msg: Message, state: FSMContext):
    await state.update_data(phone=msg.text)
    await msg.answer("email manzilingizni kiriting:")
    await state.set_state(Register.email)

@dp.message(Register.email)
async def get_email(msg: Message, state: FSMContext):
    await state.update_data(email=msg.text)
    await msg.answer("username kiriting:")
    await state.set_state(Register.username)

@dp.message(Register.username)
async def get_username(msg: Message, state: FSMContext):
    await state.update_data(username=msg.text)
    await msg.answer("parol kiriting:")
    await state.set_state(Register.password)

@dp.message(Register.password)
async def get_password(msg: Message, state: FSMContext):
    await state.update_data(password=msg.text)
    await msg.answer("profil rasmingizni yuboring:")
    await state.set_state(Register.photo)

@dp.message(Register.photo, F.photo)
async def get_photo(msg: Message, state: FSMContext):
    photo_id = msg.photo[-1].file_id
    await state.update_data(photo=photo_id)

    data = await state.get_data()

    text = (
        f" royxatdan otdingiz\n"
        f" ism: {data['full_name']}\n"
        f" tugilgan sana: {data['birth_date']}\n"
        f" telefon: {data['phone']}\n"
        f" email: {data['email']}\n"
        f" username: {data['username']}\n"
        f" parol: {data['password']}"
    )

    await msg.answer_photo(photo=data["photo"], caption=text, parse_mode="Markdown")
    await state.clear()

async def main():
    print("Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())