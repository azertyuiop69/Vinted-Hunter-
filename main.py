import os
import re
from urllib.parse import urlencode

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    synced = await bot.tree.sync()
    print(f"Connecté comme {bot.user} — {len(synced)} commande(s) synchronisée(s)")


@bot.tree.command(name="chercher", description="Rechercher un article sur Vinted")
@app_commands.describe(
    article="Nom précis de l'article recherché",
    prix_max="Budget maximum en euros"
)
async def chercher(
    interaction: discord.Interaction,
    article: str,
    prix_max: app_commands.Range[int, 1, 10000] | None = None
):
    article = re.sub(r"\s+", " ", article).strip()

    if len(article) < 2:
        await interaction.response.send_message(
            "Écris un nom d'article plus précis.",
            ephemeral=True
        )
        return

    params = {
        "search_text": article,
        "order": "price_low_to_high",
    }

    url = "https://www.vinted.fr/catalog?" + urlencode(params)

    embed = discord.Embed(
        title=f"🔎 Recherche : {article}",
        description="Voici ta recherche Vinted, triée du moins cher au plus cher.",
        color=discord.Color.blurple()
    )

    if prix_max is not None:
        embed.add_field(
            name="💶 Budget souhaité",
            value=f"{prix_max} € — applique ce prix dans les filtres Vinted.",
            inline=False
        )

    embed.add_field(
        name="🛍️ Résultats",
        value=f"[Voir les annonces correspondant à ta recherche]({url})",
        inline=False
    )

    embed.set_footer(text="Vinted Hunter • Vérifie les articles avant achat.")

    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="aide", description="Afficher l'aide de Vinted Hunter")
async def aide(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🤖 Vinted Hunter",
        description=(
            "**Commande :** `/chercher`\n"
            "**Exemple :** `/chercher article:Nike Tech prix_max:30`\n\n"
            "La recherche est triée par prix croissant."
        ),
        color=discord.Color.blurple()
    )

    await interaction.response.send_message(embed=embed, ephemeral=True)


if not TOKEN:
    raise RuntimeError("Ajoute DISCORD_TOKEN dans le fichier .env")

bot.run(TOKEN)
