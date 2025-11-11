# 🚀 Quick Setup Guide

## ✅ Current Status

Your Discord bot is **online and functional**!

- ✅ Bot connected to Discord
- ✅ 12 slash commands synced
- ✅ Webhook server active on port 8080
- ✅ Security configured with optional authentication
- ✅ New order format with Power 11, Brawler, and Choice fields

## 📝 First Steps

### 1. Invite the Bot to Your Server

Use this link to invite your bot:

```
https://discord.com/api/oauth2/authorize?client_id=1437607911227658301&permissions=326417624128&scope=bot%20applications.commands
```

### 2. Configure the Orders Channel

Once the bot is on your server, use this command:

```
/setup-orders-channel #channel-name
```

This will allow the bot to automatically create threads for each order.

### 3. Test the Commands

Try these commands to verify everything works:

```
/prices          # Display all prices
/stats           # View statistics
/dashboard       # Create the dashboard
/ranked-prices   # Complete ranked prices
```

## 🔐 Sécurité du Webhook (Recommandé)

Pour protéger votre webhook:

1. Cliquez sur l'icône de cadenas 🔒 dans Replit
2. Ajoutez un nouveau secret `WEBHOOK_SECRET`
3. Choisissez une valeur sécurisée (ex: `bs-webhook-secret-2025`)
4. Redémarrez le bot (cliquez sur le bouton ⟳)

Une fois configuré, vos requêtes webhook devront inclure:
```
Authorization: Bearer bs-webhook-secret-2025
```

## 🌐 URL du Webhook

Votre endpoint webhook est disponible à:

```
https://e03a2eb5-a522-44e8-96ae-039f96a1d3be-00-tr0xetmif8vz.spock.replit.dev:8080/webhook/order
```

Consultez `WEBHOOK_GUIDE.md` pour l'intégration complète.

## 📋 Commandes Disponibles

### Messages
- `/send` - Envoyer un message dans un canal
- `/dm` - Message privé à un utilisateur
- `/announce` - Annonce stylée avec embed

### Prix
- `/prices` - Tous les prix
- `/ranked-prices` - Prix ranked détaillés
- `/update-price` - Modifier un prix (Admin)

### Commandes
- `/add-order` - Ajouter une commande
- `/complete-order` - Compléter une commande
- `/list-orders` - Lister les commandes

### Dashboard
- `/stats` - Statistiques
- `/dashboard` - Créer le dashboard
- `/setup-orders-channel` - Configurer le canal

## 🎨 Personnalisation

Les prix sont stockés dans `data.json` et peuvent être modifiés:
- Via la commande `/update-price`
- En éditant directement le fichier `data.json`

## 🆘 Support

**Bot ne répond pas?**
- Vérifiez que le bot est en ligne (Console Replit)
- Assurez-vous d'avoir les permissions Admin
- Vérifiez les logs dans l'onglet Console

**Webhook ne fonctionne pas?**
- Vérifiez l'URL du webhook
- Confirmez que le header `Authorization` est correct
- Consultez les logs pour voir les erreurs

## 📊 Données

Toutes les données sont stockées dans `data.json`:
- Prix des services
- Commandes en cours et complétées
- Statistiques
- Configuration du bot

**Important:** Sauvegardez régulièrement ce fichier !
