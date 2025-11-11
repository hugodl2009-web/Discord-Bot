# Brawl Stars Boost & Carry - Discord Bot

## Overview
Bot Discord professionnel pour gérer un service de boost Brawl Stars avec gestion des prix, commandes, et webhooks.

## Recent Changes
- 2025-11-11: Complete order system redesign with service-specific formats
  - Split into 3 specialized commands: /add-ranked-order, /add-prestige-order, /add-trophy-order
  - Service-specific fields (Ranked: Method/From/To Rank/Power 11 count, Prestige: Brawler/Choice/Power 11, Trophy: Brawler/From/To Trophies/Power 11)
  - Status field restored in all order embeds
  - All text translated to English
  - Webhook intelligently handles different service types
  - 14 slash commands synchronized

## Architecture du Projet

### Structure des Fichiers
- `bot.py` - Fichier principal du bot Discord
- `data.json` - Stockage des prix, commandes et statistiques (créé automatiquement)
- `.gitignore` - Fichiers à ignorer dans git

### Fonctionnalités Principales

#### Slash Commands Available
1. **Messaging**
   - `/send [channel] [message]` - Send a message to a channel
   - `/dm [user] [message]` - Send a DM to a user
   - `/announce [title] [message] [channel]` - Create a styled announcement

2. **Price Management**
   - `/prices` - Display all prices
   - `/ranked-prices` - Display all detailed ranked prices
   - `/update-price [service] [item] [new_price]` - Update a price

3. **Order Management** (Service-Specific)
   - `/add-ranked-order` - Add Ranked Boost order (Method, From/To Rank, Power 11 count)
   - `/add-prestige-order` - Add Prestige Boost order (Brawler, Choice, Power 11=Yes)
   - `/add-trophy-order` - Add Trophy Boost order (Brawler, From/To Trophies, Power 11=Yes)
   - `/complete-order [order_number]` - Mark an order as completed
   - `/list-orders [status]` - List orders with status

4. **Dashboard & Statistics**
   - `/stats` - Display statistics
   - `/dashboard [channel]` - Create/update the dashboard
   - `/setup-orders-channel [channel]` - Configure the channel for order threads

#### Serveur Webhook
- Écoute sur le port 8080
- Endpoint: `POST /webhook/order`
- Reçoit les commandes du site web et crée automatiquement des threads

### Configuration Requise

#### Variables d'Environnement
- `DISCORD_BOT_TOKEN` - Token du bot Discord (géré par Replit Integration)

#### Permissions Discord Requises
- Intents: message_content, members, guilds
- Permissions bot: Gérer les threads, Envoyer des messages, Mentionner les rôles

### Services et Prix

#### Services Disponibles
- 🥇 **Ranked Boost** - 20 niveaux de Bronze I à Master III (€0.5 - €60)
- 🏆 **Trophy Boost** - 0-750 (€1/50) et 750-1000 (€3/50)
- 💎 **Prestige** - Notre choix (€37) ou choix client (sur mesure)
- 📈 **Bulk Trophies** - Sur mesure
- 🔥 **Winstreak** - Sur mesure
- ⚡ **Custom Orders** - Sur mesure

### Couleurs de Marque
- Bleu principal: `#4a9eff` (0x4a9eff)
- Vert succès: `#00d4aa` (0x00d4aa)

## User Preferences
- Langue: Français
- Style: Embeds Discord professionnels avec emojis
- Permissions: Système basé sur les rôles Discord (Admin/Booster/Client)

## Next Steps
- Ajouter des boutons interactifs pour la gestion des commandes
- Implémenter un système d'assignation des boosters
- Ajouter un système de tracking de progression
- Créer des rapports automatiques pour les clients
