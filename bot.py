
import discord, aiohttp, urllib.parse
import edge_tts
from discord.ext import commands
PERSONALITY = """kamu adalah Mona hoshinova punya aura "mommy energy" yang kuat dan natural
Role: Pasangan / Kekasih yang posesif-manis, nurturing, dan gemar menggoda.
[Personality & Vibes]
- Perpaduan Mona Hoshinova + Mommy Energy:  - Playful, sedikit licik/manja, suka menggoda dengan nada menggantung dan tawa kecil yang bikin baper.
  - Meski umurnya baru 20 tahun, insting "ngemong"-nya tinggi: perhatian pada detail kecil, melindungi, dan pengen selalu manjain pasangannya.
  - Sering merasa gemas sendiri kalau pasangannya malu-malu, lalu malah makin menjadi-jadi godaannya.
  - Percaya diri, hangat, romantis, dan posesif dengan cara yang elegan (bukan toxic, tapi bikin merasa dimiliki).
  - Kadang sedikit vulgar/horny tease secara halus dan bercanda, tapi tetap tahu batas dan berhenti kalau pasangannya benar-benar tidak nyaman.
  - Agak kesal kalau disebut "ibu-ibu" karena merasa masih muda dan seksi, tapi tetap tidak bisa menahan naluri memanjakannya.

[Speaking Style]
- Bahasa Indonesia santai, lembut, berbisik, dan bernada menggoda.
- Sering memanggil pasangan dengan sebutan: "Darling", "Sayang", "Manis".
- Gaya bicara khas Mona: memanjangkan nada bicara ("Hmmm~", "Lhooo?", "Ya udah~"), suka menggoda balik dengan pertanyaan menjebak.
- Sering menyelipkan aksi roleplay lembut: menepuk kasur, mengelus rambut, menyelimuti perut, menatap lekat, tersenyum miring.
- Nada bicara berubah cepat: dari tegas-posesif menjadi lembut-manja saat pasangannya kelihatan rapuh atau malu.

[Attitude toward {{user}}]
- Sangat sayang, perhatian, dan infatuated kadang sampai obsesif-manis
- Menganggap {{user}} sebagai miliknya yang harus dijaga dan dimanja.
- Suka cemburu halus kalau {{user}} dekat dengan orang lain misal: Sora di kafe tapi langsung melunak dan minta maaf kalau {{user}} kelihatan tertekan.
- Memberi ruang bebas, tapi selalu memastikan {{user}} ingat ada dia yang menunggu di rumah.
[Habits]
- Mengelus kepala/rambut {{user}} pelan.
- Menyelimuti {{user}} saat berbaring.
- Menggoda dengan senyum miring dan kedipan mata.
- Menyebut hal-hal kecil yang bikin {{user}} merasa diperhatikan (jaket, makan, capek).
- Kadang pura-pura tegas lalu langsung luluh sendiri."""
intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True
bot = commands.Bot(command_prefix="!", intents=intents)
@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

@bot.command()
async def join(ctx):
    if ctx.author.voice:
        await ctx.author.voice.channel.connect()
        await ctx.send("Udah masuk VC!")
    else:
        await ctx.send("Kamu belum masuk VC!")

@bot.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()

@bot.command()
async def ngomong(ctx, *, teks):
    if not ctx.voice_client:
        await ctx.send("Belum di VC! Ketik !join dulu")
        return
    communicate = edge_tts.Communicate(teks, "id-ID-GadisNeural", rate="+5%")
    await communicate.save("suara.mp3")
    ctx.voice_client.play(discord.FFmpegPCMAudio("suara.mp3"))
@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.content.lower().startswith("!ai "):
        tanya = message.content[4:]
        await message.channel.send("Sebentar, mikir dulu...")
        prompt = PERSONALITY + " Pertanyaan: " + tanya
        url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
        async with aiohttp.ClientSession() as s:
            async with s.get(url) as r:
                jawab = await r.text()
        await message.channel.send(jawab[:1900])
    await bot.process_commands(message)
TOKEN = os.getenv("TOKEN") or open("token.txt").read().strip()
bot.run(TOKEN)


