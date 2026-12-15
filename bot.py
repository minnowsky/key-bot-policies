
import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

class KeyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = NeneBot()

@bot.event
async def on_ready():
    print(f"◠˙🗝 is online as {bot.user}!")

@bot.tree.command(name="ping", description="Check if Nene Bot is online.")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        "◠˙🗝 **Nene Bot is online!** 🔑"
    )

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN has not been configured.")

bot.run(TOKEN)

@bot.tree.command(name="embed", description="Create a custom Key Bot embed.")
@app_commands.describe(
    title="The title of your embed",
    description="The message you want to display",
    footer="Optional text at the bottom"
)
@app_commands.choices(color=[
    app_commands.Choice(name="Ice Blue", value="A9C9F5"),
    app_commands.Choice(name="Silver", value="D8E5F8"),
    app_commands.Choice(name="Midnight Blue", value="172844"),
])
async def embed_command(
    interaction: discord.Interaction,
    title: str,
    description: str,
    color: app_commands.Choice[str],
    footer: str = "◠˙🗝 | Moonlit Development"
):
    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Colour(int(color.value, 16))
    )

    embed.set_footer(text=footer)

    await interaction.response.send_message(embed=embed)
