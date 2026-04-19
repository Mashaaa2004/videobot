import os
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "7755789107:AAFLO8rkGTw7ERyUe0fcF1ddPDEuAnhmmog"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(content_types=['video_note'])
async def handle_video(message: types.Message):
    # 1. Videoni yuklab olish
    file = await bot.get_file(message.video_note.file_id)
    await bot.download_file(file.file_path, "input.mp4")

    # 2. KVADRAT + ZOOM (to‘liq to‘ldiradi, fon yo‘q)
    os.system(
        "ffmpeg -y -i input.mp4 -vf scale=720:720:force_original_aspect_ratio=increase,crop=720:720 output.mp4"
    )

    # 3. Userga yuborish
    await message.answer_video(open("output.mp4", "rb"))


if __name__ == "__main__":
    executor.start_polling(dp)
