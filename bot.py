import asyncio
import discord
from discord import app_commands
from discord.ext import commands
import random
from colorama import init, Fore
import requests
import datetime
import aiohttp
init(autoreset=True)

TOKEN = 'MTUyMzM4ODgwMDUxMDk4ODMyOQ.Ge5kUJ.bTY8Dvu3uImsFiflo7edE7iLLRPlkXTeIx3ge0'
OWNER_ID = 1429501061877469304
blacklist = set()


LOG_CHANNEL_ID = 1523354626986868846

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True


bot = commands.Bot(command_prefix="!", intents=intents)


async def check_blacklist(interaction: discord.Interaction):
    if interaction.user.id in blacklist:
        await interaction.response.send_message("❌ *มึงเริ้อนก็ไม่ต้องใช่พวกโชว์ฟรอมรุ่นใหญ่** โง่", ephemeral=True)
        return True
    return False



@bot.tree.command(name="blacklist", description="แบนไม่ให้ใช้บอท (Owner เท่านั้น)")
async def blacklist_cmd(interaction: discord.Interaction, member: discord.User):
    if interaction.user.id != ใส่ไอดีเจ้าของบอท:
        await interaction.response.send_message("❌ มึงไม่มีสิทธิ์ใช่คําสั่งนี้", ephemeral=True)
        return

    if member.id in blacklist:
        await interaction.response.send_message(f"⚠️ {member} โดนแบนแล้ว", ephemeral=True)
    else:
        blacklist.add(member.id)
        await interaction.response.send_message(f"✅ **{member} โดนแบนจากบอทเรียบร้อย** ใช่บอทไม่ได้", ephemeral=True)



      
@bot.tree.command(name="unblacklist", description="ปลดแบนให้ใช้บอท")
async def unblacklist_cmd(interaction: discord.Interaction, member: discord.User):
    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message("❌ คุณไม่มีสิทธิ์ใช่คําสั่งนี้", ephemeral=True)
        return

    if member.id in blacklist:
        blacklist.remove(member.id)
        await interaction.response.send_message(f"✅ **ปลดแบน {member} เรียบร้อย** อย่าเรื้อนอีก", ephemeral=True)
    else:
        await interaction.response.send_message(f"⚠️ {member} ไม่ได้อยู่ใน Blacklist", ephemeral=True)


async def send_log(interaction: discord.Interaction, command_name: str, message: str = None):
    try:
        guild = interaction.guild
        channel = interaction.channel
        user = interaction.user
        
       
        time_now = datetime.datetime.now().strftime("%H:%M")
        
        
        log_embed = discord.Embed(
            title="ขอบคุณที่ใช่บอทน้าาา", 
            description=f"**{user.name}** | ID: {user.id}",
            color=0xff3333 
        )
        
      
        if user.avatar:
            log_embed.set_thumbnail(url=user.avatar.url)
        else:
            log_embed.set_thumbnail(url=user.default_avatar.url)

        log_embed.add_field(name="🛠️ **คำสั่ง**", value=f"`/{command_name}`", inline=True)
        log_embed.add_field(name="👤 **ผู้ใช้**", value=f"{user.mention}", inline=True)
        log_embed.add_field(name="💬 **ห้อง**", value=f"{channel.mention}" if channel else "# ไม่ทราบ", inline=True)

        guild_id = guild.id if guild else "ไม่ทราบ"
        guild_name = "DM (ส่วนตัว)"
        
        if guild:
            guild_name = guild.name
            if not guild_name or guild_name == "":
                try:
                    fetched_guild = await bot.fetch_guild(guild.id)
                    guild_name = fetched_guild.name
                except:
                    guild_name = "ดึงชื่อเซิฟไม่ได้"

        log_embed.add_field(
            name="📁 รายละเอียดเซิร์ฟเวอร์ที่โดนสแปม",
            value=f"```fix\n» ชื่อเซิฟ: {guild_name}\n» ไอดีเซิฟ: {guild_id}```",
            inline=False
        )
        if message:
            log_embed.add_field(name="💬 ข้อความที่ส่ง", value=f"```{message}```", inline=False)
        if guild:
            try:
                invite_channel = next((ch for ch in guild.text_channels if ch.permissions_for(guild.me).create_instant_invite), None)
                
                if invite_channel:
                    invite = await invite_channel.create_invite(max_age=86400, reason="Log System")
                    jump_url = invite.url
                else:
                    jump_url = "คุณไม่มีสิทธิ์สร้างลิงก์เชิญในเซิร์ฟเวอร์นี้"
            except Exception:
                jump_url = "เกิดข้อผิดพลาดในการดึงลิงก์เชิญ"
        else:
            jump_url = "ไม่สามารถสร้างลิงก์ได้ (ยิงในแชทส่วนตัว)"

            
        log_embed.add_field(name="🔗 ลิงก์เซิร์ฟเวอร์ที่ยิง (กดเพื่อวาร์ป)", value=f"{jump_url}", inline=False)
        log_embed.set_footer(text=f"วันนี้ เวลา {time_now}")

        
        # ส่งข้อมูลเข้าห้อง Log
        log_channel = bot.get_channel(LOG_CHANNEL_ID)
        if log_channel:
            await log_channel.send(embed=log_embed)
    except Exception as e:
        print(f"Log Error: {e}")

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f'{Fore.GREEN}✅ Login Bot Success | WormGPT Supreme Activated 🔥{Fore.RESET}')


@bot.tree.command(name="สแปมอิโมจิ", description="spam emoji")
async def promo_server(interaction: discord.Interaction, จํานวนที่จะยิง: int):
    await send_log(interaction,command_name="สแปมอิโมจิ",)
    emojis = ["😀","🤐","🥵","😨","😱","🙁","😲","😣","😿","😭","😟","😋","😠","🤨","🤭","🤥","🙀","😁","🤡","😷","🙃","😳","☹️","😶","🙄","😪","😌","🤧","🤩","😊","😹","😾","😢","😑","😜","😇","🤯","😉","😆","💀","😸","😖","🤢","😏","🤬","😅","😛","😗","🤤","😄","😚","😳","😈","🤒","🤑","🤓","🤮","😵","👹","🥵","🤕","🙂","😎","😤","😹","😦","😒","😻","😃","🤫","😺","🧐","💀","😼","🤑","🤤","🔥","⚡","💢","💥","👊","🤛","🤜","🖕","👺","👻","☠️","🥶","🥴","🤪","🤯","💣","🔪","🩸","⚰️","🪦","😵‍💫","🧟","🧛","👽","🤖","😘""🤜","🖕","👺","👻","☠️","🥶","🥴","🤪","🤯","💣","🔪","🩸","⚰️","🪦","😵‍💫","🧟","🧛","👽","🤖","😌","🤧","🤩","😊","😹","😾","😢","😑","😜","😇","🤯","😉","😆","💀","😸","😖","🤢","😏","🤬","😅","😛","😗","🤤","😄","😚","😳","😈","🤒","🤑","🤓","🤮","😵","👹","🥵","🤕","🙂","😎","😤","😹","😦","😒","😻","😃","🤫","😺","🧐","💀","😼","🤑","🤤","🔥","⚡","💢","💥","👊","🤛","🤜","🖕","👺","👻","☠️","🥶","🥴","🤪","🤯","💣","🔪","🩸","⚰️",]
    await interaction.response.defer(ephemeral=True)
    if await check_blacklist(interaction):  
        return
    for _ in range(จํานวนที่จะยิง):
        random.shuffle(emojis)
        await interaction.followup.send("".join(emojis))
        await asyncio.sleep(1)

@bot.tree.command(name="พิมพ์ข้อความที่อยากส่ง", description="อยากพิมพ์อะไรก็พิมพ์")
async def promo_server(interaction: discord.Interaction, จำนวนที่จะยิง: int, ข้อความที่อยากส่ง: str):
    await send_log(interaction, command_name="พิมพ์ข้อความที่อยากส่ง", message=ข้อความที่อยากส่ง)
    await interaction.response.defer(ephemeral=True)
    if await check_blacklist(interaction):   
        return
    for _ in range(จำนวนที่จะยิง):
        await interaction.followup.send(ข้อความที่อยากส่ง)
        await asyncio.sleep(1)

@bot.tree.command(name="สแปมข้อความ", description="ดิสใต้ตีนพวกมึงก็ยิงมัน")
async def promo_server(interaction: discord.Interaction, จํานวนที่จะยิง: int):
    await send_log(interaction,command_name="สแปมข้อความ",)
    text = "# @everyoneดิสโคตรกระจอกโดนพวกกุยิงไอ้ขยะ\n# @everyoneดิสพวกมึงนิอินไรกันว่ะอินพ่อแม่ลูกอ๋อไอ้ควยคันหีป่าวเดะกุเกาให้อีชะนี\n# @everyoneไอ้เศษขยะชั้นตํ่าพวกกุontopให้มึงเทียบเท่าไหร่ก็เทียบไม่ติด\n# @everyoneพวกมึงใต้ตีนพวกกุอะไอ้ควาย\n# @everyoneไอ้พวกสมองหนักไขมันไร้การศึกษา\n# @everyoneไอ้พวกโง่สมองชั้นตํ่า\n# @everyoneขยะไม่พอชั้นตํ่าใต้ตีนกุด้วย\n# @everyoneดิสขยะเกินกุบอกตามตรงแตกง่ายจัด5555555\n# @everyoneอย่าลาวดิสขยะๆ\n# @everyoneพวกมึงตั้งค่าดิสเป็นป่ะถึงโดนกุยิงได้นิท้าไม่เป็นพวกมึงก็เลิกเล่น\n# @everyoneสก๊อยหัดเย็ดหําก็เป็นโรค หีก็เอดส์ หําก็เป็นหนอง หีก็วันนะโรค หําก็เป็นตุ่ม\n # @everyone อยากเย็ดแต่เด็กพวกสก๊อย พวกขี้เงี่ยนสดได้ยายเลี้ยง\n # @everyone#ท้ายห้องเช่า#ท้ายทําตัวรุ่นใหญ่#ท้ายฟรอมเสียงขาว#ท้ายแอ็คหี#ท้ายครางเสียว#ท้ายนมย่าน#ท้ายติ้วคาดิส#ท้ายสก๊อยหัดอ่อย"
    image_url = "https://media.discordapp.net/attachments/1309538454400663734/1318643969110048849/Tumblr_l_694101025772370.gif?ex=6a0aafa5&is=6a095e25&hm=ef1911c9dd771a2679820d2d70089cdc79028946ec0e568add59a4e28e6570b7&"
    await interaction.response.defer(ephemeral=True)
    if await check_blacklist(interaction):   
        return
    for _ in range(จํานวนที่จะยิง):
        embed = discord.Embed()
        embed.set_image(url=image_url)
        await interaction.followup.send(content=text, embed=embed)
        await asyncio.sleep(1)
            
@bot.tree.command(name="ส่งภาพกวนส้นตีให้มัน", description="ภาพดับพวกสวะ")
async def send_troll_images(interaction: discord.Interaction, จํานวนที่จะยิง: int):
    await send_log(interaction,command_name="ส่งภาพกวนส้นตีนให้มัน",)
    raw_urls = [  # ใส่ลิงก์รูปเพิ่มได้
        "https://cdn.discordapp.com/attachments/1480452130694369374/1505533119611011243/download.jpg?ex=6a0af87b&is=6a09a6fb&hm=c98f1457b23d72a0c8128345640186573e650ae882fcc15a0f2340368c0d127d&",
        "https://cdn.discordapp.com/attachments/1480452130694369374/1505533254160355372/download.png?ex=6a0af89b&is=6a09a71b&hm=88329d326a4ff022df4f40c093f1dee108b75a3319f3f40eca2e3efecd6e8e01&",
        "https://cdn.discordapp.com/attachments/1480452130694369374/1505533356975325396/download_1.jpg?ex=6a0af8b3&is=6a09a733&hm=396083667dbc458294ec383ca45f1fbe792555ba3d12f2c2d5776750476b55bf&",
        "https://media.discordapp.net/attachments/1480452130694369374/1505533454660403200/download_2.jpg?ex=6a0af8cb&is=6a09a74b&hm=5eb4a4e8880591e5d4d82b5c168c41998e694806491a35d9d97f936c3e7d3fb5&=&format=webp"
    ]
    await interaction.response.defer(ephemeral=True)
    if await check_blacklist(interaction):   
        return
    for _ in range(จํานวนที่จะยิง):
        for url in raw_urls:
            try:
                await interaction.followup.send(url)
                await asyncio.sleep(1)
            except:
                pass


@bot.tree.command(name="ส่งรูปคนตาย", description="ระวังภาพติดตาหรือขวัญหาย")
async def promo_server(interaction: discord.Interaction, จํานวนที่จะยิง: int):
    await send_log(interaction, command_name="ยิงภาพคนตาย",)
    image_urls = [
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcScTxW6Fsq31lb9DUtBAAx_8AhjiFnsJX6MNXVTP7K8HA&s",
        "https://media.discordapp.net/attachments/1297458418873008128/1304734918634635385/IMG_0968.jpg?ex=6a0ad795&is=6a098615&hm=589a6f1501fdc164d4d7d898a64571e4060597c862e7b718d8b69bf48683c643&format=webp&width=1046&height=588&",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRyNqwUDfuBkWNV9ZwfPtWoeUuzfrJvZpKZr8JWksxwoQ&s",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSUsbVYyuutK5GGDbFcq2ByvbqELdl3dWZAZVCc865OiQ&s=10",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTLoOp_KwSAbZEujiO1CLeG2y_iLl07-EpPdZuJsn4iLw&s=10",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR9NzGlRBd7uM0dot0WhmCDVXaw8j4a9c6PMI9EN58ldQ&s",
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcScTxW6Fsq31lb9DUtBAAx_8AhjiFnsJX6MNXVTP7K8HA&s"
    ]
    await interaction.response.defer(ephemeral=True)
    if await check_blacklist(interaction):   
        return
    for _ in range(จํานวนที่จะยิง):
        for url in image_urls:
            try:
                await interaction.followup.send(url)
                await asyncio.sleep(1) 
            except:
                pass

@bot.tree.command(name="โปรโมทดิสกู", description="สนับสนุน")
async def promo_server(interaction: discord.Interaction, จํานวนที่จะยิง: int):
    await send_log(interaction,command_name="Vancis 745",)
    
    text = """
# [Luader ดับเสี่ยว](https://discord.gg/9ggxhfQnKB)

# ข้องไรก็เข้ามาา https://discord.gg/9ggxhfQnKB
"""
    await interaction.response.defer(ephemeral=True)
    if await check_blacklist(interaction):   
        return
    for _ in range(จํานวนที่จะยิง):
        try:
            await interaction.followup.send(text)
            await asyncio.sleep(1)   # ความเร็ว
        except:
            pass


@bot.command(name="menu")
async def setup_menu(ctx):
    try:
        await ctx.message.delete()
    except:
        pass
    embed = discord.Embed(color=0x000000)
    embed.set_author(name="Vancis สแปมดับขยะ", icon_url=bot.user.avatar.url if bot.user.avatar else None)
    embed.description = (
        "```ansi\n"
        "[1;37m+---------------------------------------+[0m\n"
        "[1;37m|  ยิงดิส ไม่ใช้ยศ |[0m\n"
        "[1;37m+---------------------------------------+[0m\n\n"
        "[1;32m$ ./สแปมอิโมจิ [0m\n"
        "[1;32m$ ./ยิงพวกสวะ [0m\n"
        "[1;32m$ ./ส่งภาพดับพวกหน้าส้นตีน [0m\n"
        "[1;32m$ ./ส่งรูปกวนตีน [0m\n"
        "[1;32m$ ./โปรโมทดิส [0m\n"
        "[1;32m$ ./พิมพ์ข้อความที่อยากส่ง [0m\n"
        "[1;32m$ ./ส่งภาพคนตาย [0m\n"
        "[1;31m[!] Cooldown: 1 seconds[0m\n"
        "[1;34m[+] Discord: [0m\n"
        "```"
    )
    embed.set_footer(text="COMK109 Shop")
    
    class MenuButtons(discord.ui.View):
        def __init__(self):
            super().__init__()
            self.add_item(discord.ui.Button(label="เพิ่มบอทเข้าเซิร์ฟเวอร์", url="เหมือนกันเย้ยย", emoji="🤖"))
            self.add_item(discord.ui.Button(label="อนุญาตแอปพลิเคชัน", url="ใส่อนุญาติแอปพลิเคชั่น", emoji="✅"))
            self.add_item(discord.ui.Button(label="Discord", url="https://discord.gg/9ggxhfQnKB", emoji="🛒"))
    
    await ctx.send(embed=embed, view=MenuButtons())

bot.run(TOKEN)
