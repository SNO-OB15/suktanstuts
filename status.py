import discord
from discord.ext import commands

TOKEN = "sss"  
OWNER_ID = 720887130267582535 # 자기유저아이디 넣기

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


status_map = {
    "학교": {"처리여부": "디코는 가능하나 답변이 느림", "button": discord.ButtonStyle.success},
    "디스코드 온라인": {"처리여부": "디코 가능", "button": discord.ButtonStyle.success},
    "학원": {"처리여부": "디코 거의 불가능", "button": discord.ButtonStyle.danger},
    "잠": {"처리여부": "디코 불가능", "button": discord.ButtonStyle.secondary},
    "개인적인 사정": {"처리여부": "곧 돌아옴", "button": discord.ButtonStyle.secondary},
}


class StatusView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def update_embed(self, interaction: discord.Interaction, status: str):
        if interaction.user.id != OWNER_ID:
            await interaction.response.send_message("❌ 이 버튼은 서버 오너만 누를 수 있습니다.", ephemeral=True)
            return

        info = status_map[status]
        embed = discord.Embed(
            title="석탄의 현재 상태",
            description=(
                f"현재 상태 : {status}\n"
                f"티켓 처리 가능여부 : {info['처리여부']}"
            ),
            color=discord.Color.green()  
        )
        await interaction.response.edit_message(embed=embed, view=self)

    
    @discord.ui.button(label="학교", style=status_map["학교"]["button"])
    async def school(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.update_embed(interaction, "학교")

    @discord.ui.button(label="디스코드 온라인", style=status_map["디스코드 온라인"]["button"])
    async def online(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.update_embed(interaction, "디스코드 온라인")

    @discord.ui.button(label="학원", style=status_map["학원"]["button"])
    async def academy(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.update_embed(interaction, "학원")

    @discord.ui.button(label="잠", style=status_map["잠"]["button"])
    async def sleep(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.update_embed(interaction, "잠")

    @discord.ui.button(label="개인적인 사정", style=status_map["개인적인 사정"]["button"])
    async def personal(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.update_embed(interaction, "개인적인 사정")



@bot.tree.command(name="생성", description="상태창을 생성합니다.")
async def create(interaction: discord.Interaction):
    embed = discord.Embed(
        title="석탄의 현재 상태",
        description="현재 상태 : N/A\n티켓 처리 가능여부 : N/A",
        color=discord.Color.green()
    )
    view = StatusView()
    await interaction.response.send_message(embed=embed, view=view)


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ 석탄 상태봇이 로그인되었습니다: {bot.user}")


bot.run(TOKEN)
