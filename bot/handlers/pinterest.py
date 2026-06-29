import os

import sqlalchemy
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from yt_dlp import YoutubeDL
import redis.asyncio as aioredis

router = Router()

r = aioredis.Redis(host='redis', port=6379, password='MySecurePassword123', decode_responses=True)

LIMIT = 10
EXPIRE = 7200

@router.message(F.text)
async def pinterest_downloader(message: Message):
    url = message.text.strip()
    if "pinterest.com" not in url and "pin.it" not in url:
        return
    key = f"limit:{message.from_user.id}"
    count = await r.get(key)
    count = int(count) if count else 0
    if count >= LIMIT:
        ttl = await r.ttl(key)
        hours = ttl // 3600
        minutes = (ttl % 3600) // 60
        await message.answer(f"⛔ Limit tugadi! {hours} soat {minutes} daqiqadan keyin urinib ko'ring.")
        return
    pipe = r.pipeline()
    await pipe.incr(key)
    if count == 0:
        await pipe.expire(key, EXPIRE)
    await pipe.execute()
    wait_msg = await message.answer("📥 Video yuklanmoqda...")
    try:
        file_name = f"video_{message.from_user.id}.mp4"
        ydl_opts = {
            "format": "bv*+ba/b",
            "outtmpl": file_name,
            "merge_output_format": "mp4",
            "ffmpeg_location": "/usr/bin/ffmpeg",
            "quiet": True,
        }
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        video = FSInputFile(file_name)
        await message.answer_video(video=video, caption="✅ Tayyor")
        os.remove(file_name)
        await wait_msg.delete()
    except Exception as e:
        await wait_msg.edit_text(f"❌ Xatolik yuz berdi:\n{e}")






