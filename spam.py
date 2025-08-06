import discord
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True  
bot = commands.Bot(command_prefix="?", intents=intents)

class View(discord.ui.View):
    def __init__(self, mensaje: str):
        super().__init__()
        self.mensaje = mensaje
    
    @discord.ui.button(label="Spam", style=discord.ButtonStyle.red, custom_id="holaxd")
    async def spam(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(self.mensaje)
        for i in range(4):
            await interaction.followup.send(self.mensaje)
        

@bot.tree.command(name="spamraid")
async def spam(interaction:discord.Interaction, mensaje:str):
    view = View(mensaje)
    await interaction.response.send_message(view=view, ephemeral=True)
    
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f'Bot conectado como {bot.user}')
    
bot.run("TOKEN")