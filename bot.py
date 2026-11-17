import os

import discord
from discord.ext import tasks

# ===== ตั้งค่า =====
TOKEN = ""  # ปล่อยว่างไว้ ใช้ DISCORD_TOKEN ใน Railway แทน
VOICE_CHANNEL_ID = 1550807377937174612
# ===================

client = discord.Client(intents=discord.Intents.default())


@tasks.loop(seconds=30)
async def keep_voice():
    """เช็กทุก 30 วิ ถ้าบอทหลุดจากห้องเสียงให้เข้าใหม่"""
    vch = client.get_channel(VOICE_CHANNEL_ID)
    if vch is None:
        print("หาห้องเสียงไม่เจอ (เช็ก ID และสิทธิ์ดูช่อง)", flush=True)
        return
    vc = vch.guild.voice_client
    try:
        if vc is None or not vc.is_connected():
            if vc is not None:
                await vc.disconnect(force=True)
            await vch.connect(reconnect=True, self_deaf=True)
            print("เข้าห้องเสียงแล้ว", flush=True)
        elif vc.channel.id != vch.id:
            await vc.move_to(vch)
    except Exception as e:
        print(f"voice error: {e}", flush=True)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}", flush=True)
    if not keep_voice.is_running():
        keep_voice.start()


token = TOKEN or os.environ.get("DISCORD_TOKEN")
if not token:
    raise SystemExit("ยังไม่ได้ใส่ token")
if not VOICE_CHANNEL_ID:
    raise SystemExit("ยังไม่ได้ใส่ VOICE_CHANNEL_ID")
client.run(token)
