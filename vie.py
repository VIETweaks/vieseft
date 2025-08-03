from discord.ext import commands
import discord
import aiohttp
import json
import requests
from io import BytesIO
import asyncio
import random 
# -*- coding: utf-8 -*-
"""Vie Tweaks Selfbot
Author: Vie
Date: 2024-01-01
Description: A selfbot for Discord that provides various commands and functionalities.
License: MIT License
"""
# This selfbot is intended for educational purposes only. Use at your own risk.
# Vie Tweaks Selfbot
# Read token from C:\token.txt
try:
    with open('C:\\vieseft\\token\\token.txt', 'r') as file:
        TOKEN = file.read().strip()
except FileNotFoundError:
    print("Error: token.txt not found in C:\\vieseft\\token\\. Please run setup.bat to create it.")
    exit(1)
except Exception as e:
    print(f"Error reading token: {e}")
    exit(1)

API_KEY = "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" 

bot = commands.Bot(command_prefix="!", self_bot=True, help_command=None)

@bot.event
async def on_ready():
    print(f"đã đăng nhập dưới tên {bot.user}")

@bot.command()
async def trogiup(ctx):
    commands_list = {
        " + !trogiup " : "Hiển thị trợ giúp",
        " + !ping " : "Tính năng ẩn : RAID (Loại : Nhẹ+)",
        " + !tinhnangan1 " : "Tính năng ẩn : RAID (Loại : Nhẹ)",
        " + !tinhnangan2 " : "Tính năng ẩn : RAID (Loại : Trung Bình)",
        " + !tinhnangan3 " : "Tính năng ẩn : RAID (Loại : Khá Mạnh)",
        " + !kiss " : "Hun member (Khá dâm)",
        " + !slap " : "Tát member (Khá Kích Thích)",
        " + !checkinfo " : "Thông tin người dùng",
        " + !tic " : "Ticket",
        " + !banggia " : "Hiển thị bảng giá",
        " + !wlc " : "Chào mừng thành viên mới",
        " + !ai  " : "Trợ giúp (Chậm)",
        " + !check " : "Check người dùng",
        " + !danhgia " : "Đánh giá máy chủ Vie Tweaks !"
        # Thêm lệnh khác tại đây
    }

    response = " # 📜 Danh sách lệnh của Vie-Bot : \n" "** ⚡ Hệ thống lệnh MẠNH NHẤT lịch sử nhân loại !!** \n"
    for cmd, desc in commands_list.items():
        response += f"**{cmd}**: {desc}\n"
    
    await ctx.send(response)

@bot.command()
async def ping(ctx):
    await ctx.message.delete()
    await ctx.send("https://discord.gg/vie-tweaks\n"
                    "https://discord.gg/vie-tweaks\n")




@bot.command()
async def banggia(ctx, member: discord.Member = None):
    await ctx.message.delete()  
    messages = [
        "** 🐳 Dưới đây là bản giá những sản phẩm của chúng tớ ạ  : **\n"
        " - Vie Standard Tweaks (App) : 99k \n"
        " - Vie Premium Tweaks (App) : 129k \n "
        " - Vie Ultra Tweaks (App) : 399k \n"
        "Bạn thân iuuu {mention} có thể tạo [ꔫ﹒﹒ticket﹒⟢](https://discord.com/channels/1274585470633906176/1310586611645419571) để mua nhé ạ  \n"

        
    ]



@bot.command()
async def qr(ctx):
    await ctx.message.delete()
    await ctx.send("https://cdn.discordapp.com/attachments/1393590995551129600/1397511893492568204/Messenger_creation_DCCD06A7-B722-4F36-B0C3-089C293C8D2B-1.png?ex=68869b1f&is=6885499f&hm=354b852919a0c044fa8bb5cfa8e03e5dbee3740e9118d6f53d44f4c9c1ccbaf3&")
    await ctx.send("Stk:4813205368139\nTÊN: DANG VAN VINH\nName Bank : Agribank")

@bot.command()
async def legit(ctx):
    await ctx.message.delete()
    await ctx.send(
                "** ^^Nếu bạn dành 0,01% tin tưởng vào Vie Tweaks\n                 Chúng tôi sẽ chứng minh 99,99% còn lại^^\n\n**"
    )

@bot.command()
async def ai(ctx, *, prompt=None):
    if not prompt:
        await ctx.reply("❌wrong syntax, please use`ai <msg content>`")
        return

    
    msg = await ctx.reply("Responding...")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "tngtech/deepseek-r1t2-chimera:free",  
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload) as resp:
                data = await resp.json()

        if "choices" in data and data["choices"]:
            reply = data["choices"][0]["message"]["content"]
            await msg.edit(content="# Answer:\n" + reply[:1900])  
        else:
            await msg.edit(content="⚠️ Fail:\n" + json.dumps(data, indent=2, ensure_ascii=False))

    except Exception as e:
        await msg.edit(content=f"❌ Lỗi: {e}")

@bot.command()
async def check(ctx, *, query: str = None):
    await ctx.message.delete()

    if not query:
        msg = await ctx.send("❌ Please use: `check <username>` or `check @user>`")
        await msg.delete(delay=4)
        return

    found = None

   
    if query.startswith("<@") and query.endswith(">"):
        user_id = query.strip("<@!>")
        found = bot.get_user(int(user_id))

   
    elif query.isdigit():
        found = bot.get_user(int(query))

   
    else:
        for user in bot.users:
            full_name = f"{user.name}#{user.discriminator}"
            if query.lower() in full_name.lower():
                found = user
                break

    if not found:
        msg = await ctx.send("⚠️ User not found in cache.")
        await msg.delete(delay=4)
        return

    try:
        avatar_url = found.avatar.url if found.avatar else found.default_avatar.url
        response = requests.get(avatar_url)
        img_data = BytesIO(response.content)
        file = discord.File(img_data, filename="avatar.png")

        text = (
            f"📋 **User Info**\n"
            f"• Username: `{found.name}#{found.discriminator}`\n"
            f"• ID: `{found.id}`\n"
            f"• Bot: `{found.bot}`\n"
            f"• Created: `{found.created_at.strftime('%Y-%m-%d %H:%M:%S')}`"
        )
        await ctx.send(content=text, file=file)

    except Exception as e:
        msg = await ctx.send(f"❌ Failed to fetch user info: {e}")
        await msg.delete(delay=4)

@bot.command()
async def tinhnangan1(ctx, member: discord.Member = None):
    """Gửi 5 tin nhắn định sẵn + ping user mỗi tin nhắn"""
    await ctx.message.delete()  
    
    
    messages = [
        "# Dậy đê tối rồi !! {mention}",
        "# Dậy đê tối rồi !! {mention}",
        "# Dậy đê tối rồi !! {mention}",
        "# Dậy đê tối rồi !! {mention}",
        "# Dậy đê tối rồi !! {mention}!"
    ]
    
    random.shuffle(messages) 

    try:
        for msg in messages:
            formatted_msg = msg.format(mention=member.mention if member else "")
            await ctx.send(formatted_msg)
            await asyncio.sleep(1.3)
    except Exception as e:
        print(f"[LỖI] {e}")        


@bot.command()
async def tinhnangan2(ctx, member: discord.Member = None):
    """Gửi 5 tin nhắn định sẵn + ping user mỗi tin nhắn"""
    await ctx.message.delete()  
    
    
    messages = [
        "# Nhắm bú đít tao hay bú lồn con đỉ má mày chín ngày mười đêm đợi thần thánh nhân danh rồi vác cái bản mặt ra trị tội dùng điệu hổ li sơn ai ngờ nhắm gà trúng vịt đụng trúng thằng cha mày đang đá phò ngoảnh đầu lại thấy hai mẹ con mà muốn cụp đầu khóc lóc lìa tai bị dí tới sứt đầu mẻ trán còn không phục nằm lí xuống giãy đành đạch  như cá chiên mà không cho dầu đợi tao niệm thần chú vong linh gọi cô hồn các đảng xuống nắm đầu con đỉ tam tai nhà mày xuống âm ti khèo quặng sắt đem bố thí thằng cha mày đúc ra cái riều đem đổ đầu thú má mày dập đầu xuống sông Hoàng Hà chừng nào máu đỏ sông trông trời đất thì vớt xác thú má mày lên đây chắp tay lạy phật cúng hồn ba cái để oan hồn chướng khí thú má mày được siêu thoát tương lai khỏi thành cô hồn đợi tháng bảy có chùa phật kinh cúng bái như cho cứt đem về ăn tạm rồi hớp hồn ba thằng ắt ơ đầu đừng xó chợ dùng mỹ nhân kế định tiếp cận thằng cha mày trả lại mối thù năm xưa hay hẹn ước 10 năm chôn nhau cắt rốn xòe ngôn phun nọc độc định hạ thủ cha hạ sát mẹ mà trượt chân té ngã vô lồn của bả xem hai ông bà già đồng tâm hiệp lực nhét mày vô tử cung lọt vào buồng trứng xem cá mè một lứa hai ông cha bà má mày cũng là người sai vặt do tao sai khiến dẫn bảo đến bước đường cùng hóa thành trò tiêu khiển cho yêu ma quỷ quái yêu nghiệt đến làm càn đi cúng ba âm hồn nửa mùa khiếp sau mua may bán đắt giữ lại cái nết sống không bú cu đời không nể tương lai truyền cho con cháu đem đi xả thân cứu nước bú cu chiến sĩ trong chiến trường gọi địch biết ta trăm trận trăm thắng hay kẻ thù của kẻ thù là bạn rủ quân thù đi bú cu bú cặc chung rồi giảng hòa đem lại hòa bình theo cách chính cống mang ra tòa xử tội thì đem lí do bú cu ra thanh minh oan chuộc gọi ma quỷ tới tâng trang mình về động đĩ chuyển đổi giới tính từ mê cu đang liếm lồn sát đất đợi con đỉ má mày chuyển nghề rồi vớt xác bả xuống âm ti cho kinh thiên động địa hả{mention}",
        "# Địt mẹ chị tạt tai lai ranh thằng phò nha địt mẹ chửi chị chị vặn cặc ra làm 5 6 mảnh chứ ở đó ba hoa chị cạo chụi lông cặc cần tao nhét máu lồn vô cái mồm mày không mà ăn nói xàm lồn vậy war ngôm cop chị ịa phọt cứt vô mặt cưng đừng có tưởng chị mày hiền nha chị quay lồn cho vài con đĩ ngông nghênh đó địt mẹ tao chôn sống con mụ nội thằng cố ngoại con bà già nhà mày phải tu 10 kiếp mới được như mẹ mồm còn hôi sữa chó mà đòi đi war à chị nhét cứt zô cuống họng lồn nhà mày đó bập bẹ lên sàn war oai cái máu lồn cha đẻ nhà mày chị đục cái mặt lồn nhà mày ra nha thằng phò non ngôn lồn chơi cop ngôn chị đây ĩa vô mặt chứ đừng nứng cặc lâu ngày cái nước lồn nó thấm zô não mày rồi à ăn nói lăng nhăng xàm chó vậy tao chửi cho 5 đời 7 kiếp nhà mày phải dập cái lồn mu{mention}",
        "# Mấy con đĩ tai ương ngóc đầu lên nhìn chị mày nè gõ được vài ba câu ngôn cứ nghĩ mình lên dân war real nhưng ai ngờ là dân war fake thôi bé tao sẽ là người đạp lồn mày xuống 18 tầng địa ngục dí con cặc bự vào lồn mày cho mày rên lên ôi mấy thằng đàn ông cũng mê cái lồn nhiều lông của mày trông mùi thối bốc ra từ bướm mày rồi thật kinh tởm cho cho những con người xung quanh mày được bú buồi trai nên ra dáng con phò trước mặt mọi ngườigái đã nứng rồi thì banh lồn ra tao gạ cho mười anh địt nát lồn mày nha con đĩ của thế giới mày bị thiếu ăn hả suốt ngày húp tinh trùng vậy con phò quốc dân?trong bầu không khí ô nhiễm do mày tạo ra đã làm trái đất sắp bị ô nhiễm mức nghiêm trọng nên tao sẽ chặt xác mày ra thành từng mảnh rồi đầu mày tao sẽ cho chó gặm đến lòi hai con mắt lồn của mày ra còn lồn mày thì tao sẽ đá bay ra khỏi vũ trụ này rồi đá văng cái nếp ngông cặc của mày ra khỏi thế giới này păi con uống dâm thủy thay cơm nha con lồn mãi mãi liếm chân dòng họ nhà tao{mention}",
        "# Đụ mẹ mày con ôn lồn tu phách như mày dơ mà dơ từ lúc sinh ra kiếm sục co đĩ mẹ mày hả con phò nát sủa tiếng chó hoang mang tán xéo mỏ lồn mày liền Để đào mộ con gái mẹ mày lên h saoo hay giờ kêu thằng cha mày đụ nát lồn mày hả em đụ cho tinh trùng dơ tinh trùng khuyết tật nó sồn lên não mày được mày bớt ngu lồn lại{mention}",
        "# Nè thằng chó ra nghe bố nói này Ngày xưa mẹ con mất trinh non cũng là vì bố đấy Rồi mẹ con đái ỉa ra con cũng là do bố cấy Rồi mẹ mài sinh ra mài như một thằng quái thú Mỗi lần cho bú tao phải đút cu vào trong mồm mài vì con mẹ mài ko có vú{mention}!"
    ]
    
    random.shuffle(messages) 

    try:
        for msg in messages:
            formatted_msg = msg.format(mention=member.mention if member else "")
            await ctx.send(formatted_msg)
            await asyncio.sleep(1.3)
    except Exception as e:
        print(f"[LỖI] {e}")
loop_flags = {}
@bot.command()
async def tinhnangan3(ctx):
    await ctx.message.delete()
    loop_flags[ctx.channel.id] = True
    while loop_flags.get(ctx.channel.id, False):        
        await ctx.send("ㅤ\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nㅤ")
        time.sleep(2)

KISS_GIFS = [
    "https://tenor.com/view/anime-kiss-gif-12804579658158724318",
    "https://tenor.com/view/kiss-gif-26337089",
    "https://tenor.com/view/usui-misa-anime-kiss-gif-3808415718451535541",
    "https://tenor.com/view/girl-anime-kiss-i-love-you-gif-2024647334029262493",
    "https://tenor.com/view/flamez-ivo-anime-couple-kissing-ai-generated-gif-18129908473711785985"
]

@bot.command()
async def kiss(ctx, user: discord.User = None):
    await ctx.message.delete()
    if not user:
        await ctx.send("❌ Please mention someone to kiss. Example: `kiss @user`", delete_after=4)
        return

 
    chosen_gif = random.choice(KISS_GIFS)

  
    await ctx.send(f"wow, {ctx.author.mention} kissed {user.mention}! ´꒳`")  
    await ctx.send(chosen_gif)  



HUG_GIFS = [
    "https://tenor.com/view/syno-i-love-you-syno-synowithazero-gif-2023483407273504018",
    "https://tenor.com/view/alice-vt-gif-25825873",
    "https://tenor.com/view/anime-couples-couple-hug-fall-gif-26326658"
]

@bot.command()
async def hug(ctx, user: discord.User = None):
    await ctx.message.delete()
    if not user:
        await ctx.send("❌ Please mention someone to hug. Example: `hug @user`", delete_after=4)
        return

 
    chosen_gif2 = random.choice(HUG_GIFS)

  
    await ctx.send(f"wow, {ctx.author.mention} hugged {user.mention}! ´꒳` ")  
    await ctx.send(chosen_gif2)

SLAP_GIFS = [
    "https://tenor.com/view/girl-slap-anime-mad-student-gif-17423278",
    "https://tenor.com/view/yuuri-gif-17416729081201359957",
    "https://tenor.com/view/fly-away-slap-smack-anime-mad-gif-17845941"
]

@bot.command()
async def slap(ctx, user: discord.User = None):
    await ctx.message.delete()
    if not user:
        await ctx.send("❌ Please mention someone to slap. Example: `hug @user`", delete_after=4)
        return

 
    chosen_gif3 = random.choice(SLAP_GIFS)

  
    await ctx.send(f"{ctx.author.mention} slapped {user.mention}! ´꒳` ")  
    await ctx.send(chosen_gif3)   

@bot.command()
async def checkinfo(ctx, member: discord.Member = None):
    member = member or ctx.author

    # Tạo nội dung chuỗi thông tin
    info = f"**Thông tin người dùng:**\n"
    info += f"- Tên: {member.name}#{member.discriminator}\n"
    info += f"- ID: {member.id}\n"
    info += f"- Ngày tạo tài khoản: {member.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n"

    if hasattr(member, 'joined_at') and member.joined_at:
        info += f"- Ngày tham gia server: {member.joined_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
    else:
        info += "- Ngày tham gia server: Không thể lấy thông tin\n"

    await ctx.send(info)

@bot.command()
async def danhgia(ctx):
    await ctx.message.delete()
    await ctx.send(
        "**ꔫ:bananahub: Hãy đánh giá chúng mìnhhh khi có trải nghiệm tốt nhé ạ :bananahub:ꔫ \n*"
        "**- Đánh giá dành cho Premium : [✧˖°・𝖥𝖾𝖾𝖽𝖻𝖺𝖼𝗄𝗌](https://discord.com/channels/1274585470633906176/1352619671526051893)\n"
        "**- Đánh giá dành cho Free : [✧˖°・𝖥𝖾𝖾𝖽𝖻𝖺𝖼𝗄𝗌 - Free](https://discord.com/channels/1274585470633906176/1396044323463888956)\n"
    )

@bot.command()
async def wlc(ctx, member: discord.Member = None):
    """Gửi 5 tin nhắn định sẵn + ping user mỗi tin nhắn"""
    await ctx.message.delete()  
    
    
    messages = [
        "** • ───── • ⬪ 𝗪 𝗔 𝗦 𝗦 𝗨 𝗣 🐳 ⬪ • ───── •\n\n**"
        "✦ Ghé qua [✧˖°﹒information](https://discord.com/channels/1274585470633906176/1341814027403137045) để tìm hiểu server nè.\n"
        "✦ Bấm vào kênh [✧˖°﹒𝖿𝗋𝖾𝖾-𝗍𝗐𝖾𝖺𝗄𝗌](https://discord.com/channels/1274585470633906176/1310102706467115131) và [✧˖°﹒𝖿𝗋𝖾𝖾-𝗍𝗐𝖾𝖺𝗄𝗂𝗇𝗀-𝗎𝗍𝗂𝗅𝗂𝗍𝗒](https://discord.com/channels/1274585470633906176/1362990506359001268) để lấy file optimization nhé. \n"
        "✦ Well well {mention} hãy chat để chia sẻ những nỗi ức hận trong lòng của cậu cho chúng tớ nhé !! \n "
        
    ]
    
    random.shuffle(messages) 

    try:
        for msg in messages:
            formatted_msg = msg.format(mention=member.mention if member else "")
            await ctx.send(formatted_msg)
            await asyncio.sleep(1.3)
    except Exception as e:
        print(f"[LỖI] {e}")   

@bot.command()
async def tic(ctx, member: discord.Member = None):
    """Gửi 5 tin nhắn định sẵn + ping user mỗi tin nhắn"""
    await ctx.message.delete()  
    
    
    messages = [
        "**ꔫ Nếu cần hỗ trợ hãy vào [ꔫ﹒﹒ticket﹒⟢](https://discord.com/channels/1274585470633906176/1310586611645419571) hộ chúng mình nhé bạn iuuu {mention} ꔫ \n**"
        
    ]
    
    random.shuffle(messages) 

    try:
        for msg in messages:
            formatted_msg = msg.format(mention=member.mention if member else "")
            await ctx.send(formatted_msg)
            await asyncio.sleep(1.3)
    except Exception as e:
        print(f"[LỖI] {e}")   
    
    
    








try:
    bot.run(TOKEN)
except discord.errors.LoginFailure:
    print("Error: Invalid token in C:\\vieseft\\token\\token.txt. Please update the token using setup.bat (option 3).")
    exit(1)