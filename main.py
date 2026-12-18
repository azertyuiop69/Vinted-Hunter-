import os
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
    try:
        synced = await bot.tree.sync()
        print(f"Connecté comme {bot.user} — {len(synced)} commande(s) synchronisée(s)")
    except Exception as exc:
        print(f"Erreur de synchronisation : {exc}")

@bot.tree.command(name="chercher", description="Créer une recherche Vinted triée du moins cher au plus cher")
@app_commands.describe(
    article="Ce que tu recherches (ex. Nike Tech)",
    prix_max="Prix maximum en euros (facultatif)"
)
async def chercher(interaction: discord.Interaction, article: str, prix_max: app_commands.Range[int, 1, 10000] | None = None):
    params = {
        "search_text": article,
        "order": "price_low_to_high",
    }
    url = "https://www.vinted.fr/catalog?" + urlencode(params)

    embed = discord.Embed(
        title=f"🔎 Recherche Vinted : {article}",
        description="Résultats à consulter sur Vinted, triés par prix croissant.",
        color=discord.Color.blurple(),
    )
    if prix_max is not None:
        embed.add_field(
            name="Budget maximum souhaité",
            value=f"{prix_max} € (à vérifier dans les filtres Vinted)",
            inline=False,
        )
    embed.add_field(name="Ouvrir la recherche", value=f"[Voir les annonces sur Vinted]({url})", inline=False)
    embed.set_footer(text="Vinted Hunter • Les prix et disponibilités peuvent changer.")
    await interaction.response.send_message(embed=embed, ephemeral=False)

@bot.tree.command(name="aide", description="Afficher l'aide de Vinted Hunter")
async def aide(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🤖 Vinted Hunter — Aide",
        description=(
            "**/chercher article prix_max**\n"
            "Exemple : `/chercher article:Nike Tech prix_max:30`\n\n"
            "**/aide**\n"
            "Affiche ce message."
        ),
        color=discord.Color.blurple(),
    )
    embed.add_field(
        name="À savoir",
        value="Le bot ouvre une recherche Vinted triée par prix. Il ne collecte pas les annonces en arrière-plan et n'envoie pas encore d'alertes automatiques.",
        inline=False,
    )
    await interaction.response.send_message(embed=embed, ephemeral=True)

if not TOKEN:
    raise RuntimeError("Ajoute DISCORD_TOKEN dans le fichier .env")
bot.run(TOKEN)
