# 🎮 Brawl Stars Boost & Carry - Discord Bot

Professional Discord bot to manage your Brawl Stars boost service.

## 🚀 Features

### 📨 Messaging Commands
- `/send` - Send a message to a channel
- `/dm` - Send a direct message to a user
- `/announce` - Create a styled announcement

### 💰 Price Management
- `/prices` - Display all prices
- `/ranked-prices` - View all detailed ranked prices
- `/update-price` - Update a price (Admin)

### 📦 Order Management
- `/add-ranked-order` - Add a Ranked Boost order (Method, From/To Rank, Total Power 11 Brawlers)
- `/add-prestige-order` - Add a Prestige Boost order (Brawler, Choice, Power 11 = Yes)
- `/add-trophy-order` - Add a Trophy Boost order (Brawler, From/To Trophies, Power 11 = Yes)
- `/complete-order` - Mark an order as completed
- `/list-orders` - List orders (with optional filter, shows status)

### 📊 Statistics & Dashboard
- `/stats` - Display statistics
- `/dashboard` - Create/update the dashboard
- `/setup-orders-channel` - Configure the channel for threads

## 🎨 Services Disponibles

| Service | Prix | Emoji |
|---------|------|-------|
| Ranked Boost | €0.5 - €60 | 🥇 |
| Trophy Boost (0-750) | €1 per 50 | 🏆 |
| Trophy Boost (750-1000) | €3 per 50 | 🏆 |
| Prestige (Our choice) | €37 | 💎 |
| Bulk Trophies | Custom | 📈 |
| Winstreak | Custom | 🔥 |
| Custom Orders | Custom | ⚡ |

## 🌐 Intégration Webhook

Le bot inclut un serveur webhook pour recevoir automatiquement les commandes de votre site web.

**URL du Webhook:**
```
https://e03a2eb5-a522-44e8-96ae-039f96a1d3be-00-tr0xetmif8vz.spock.replit.dev:8080/webhook/order
```

**Format JSON:**
```json
{
  "order_number": "BS-12345",
  "user_email": "client@example.com",
  "service": "Ranked Boost"
}
```

Consultez `WEBHOOK_GUIDE.md` pour plus de détails sur l'intégration.

## ⚙️ Configuration

### Première Utilisation

1. **Inviter le bot sur votre serveur Discord**
   - Bot ID: `1437607911227658301`
   - Permissions requises: Gérer les threads, Envoyer des messages, Mentionner les rôles

2. **Configurer le canal de commandes**
   ```
   /setup-orders-channel #commandes
   ```

3. **Tester les fonctionnalités**
   ```
   /prices
   /stats
   /dashboard
   ```

### Permissions Requises

Les commandes d'administration nécessitent la permission "Administrateur" sur Discord.

## 📁 Structure du Projet

```
.
├── bot.py              # Bot Discord principal
├── data.json           # Base de données JSON (auto-créé)
├── README.md           # Ce fichier
├── WEBHOOK_GUIDE.md    # Guide d'intégration webhook
├── replit.md           # Documentation du projet
└── .gitignore          # Fichiers ignorés par git
```

## 🎨 Couleurs de Marque

- Bleu principal: `#4a9eff`
- Vert succès: `#00d4aa`

## 🔒 Sécurité

- ✅ Token Discord stocké en sécurité dans les secrets Replit
- ✅ Permissions basées sur les rôles Discord
- ✅ Données sauvegardées localement en JSON

## 📝 Logs

Le bot est en cours d'exécution. Vérifiez les logs dans l'onglet "Console" de Replit.

## 🆘 Support

Pour toute question ou problème:
1. Vérifiez que le bot est bien en ligne
2. Assurez-vous d'avoir les permissions nécessaires
3. Consultez les logs pour les erreurs

---

**Status:** ✅ Bot en ligne et opérationnel
**Commandes synchronisées:** 12
**Serveur webhook:** Port 8080
