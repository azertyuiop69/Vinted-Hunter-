# Vinted Hunter — bot Discord

## Fonctionnement
- `/chercher article:Nike Tech` crée une recherche Vinted triée par prix croissant.
- `/chercher article:Nike Tech prix_max:30` affiche aussi le budget souhaité à appliquer dans les filtres Vinted.
- `/aide` affiche l'aide.

Cette première version ne scrape pas Vinted, ne contourne pas ses protections et ne surveille pas automatiquement les annonces. Les filtres de prix peuvent être appliqués sur Vinted après ouverture du lien.

## Installation
1. Installe Python 3.11 ou plus récent.
2. Dans un terminal, place-toi dans ce dossier.
3. Installe les dépendances :
   `python -m pip install -r requirements.txt`
4. Renomme `.env.example` en `.env` puis ajoute le token de ton bot Discord.
5. Lance :
   `python main.py`

## Créer le bot Discord
1. Va sur https://discord.com/developers/applications
2. Clique sur New Application et donne-lui un nom.
3. Ouvre l'onglet Bot puis crée le bot.
4. Réinitialise/copie son token et colle-le dans `.env`.
5. Dans OAuth2 > URL Generator, coche `bot` et `applications.commands`.
6. Pour les permissions, coche `Send Messages` et `Embed Links`.
7. Ouvre l'URL générée pour inviter le bot sur ton serveur.

Ne partage jamais le token du bot. Si tu l'as publié par erreur, réinitialise-le dans le portail développeur.
