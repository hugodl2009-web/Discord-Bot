# Changelog

## Version 2.1 - Service-Specific Order Format (November 11, 2025)

### 🎯 Major Redesign
Complete restructuring of order system to match exact business requirements with service-specific fields.

### 📋 Order Formats by Service Type

#### 🥇 Ranked Boost Orders
**Display Fields:**
- 🎲 Order Number
- 📋 Service Type (Ranked Boost)
- 💬 Discord User
- ⚙️ Method (Boost or Carry)
- 📊 From Rank
- 🎯 To Rank
- 💪 Power 11 Brawlers (total count)
- 📍 Status (In Progress/Completed)

**Command:** `/add-ranked-order`

#### 💎 Prestige Boost Orders
**Display Fields:**
- 🎲 Order Number
- 📋 Service Type (Prestige Boost)
- 💬 Discord User
- 💪 Power 11 (Always "Yes" - mandatory)
- 🎯 Brawler
- 🎯 Choice (Our choice / Customer choice)
- 📍 Status (In Progress/Completed)

**Command:** `/add-prestige-order`

#### 🏆 Trophy Boost Orders
**Display Fields:**
- 🎲 Order Number
- 📋 Service Type (Trophy Boost)
- 💬 Discord User
- 💪 Power 11 (Always "Yes" - mandatory)
- 🎯 Brawler
- 📊 From Trophies
- 🎯 To Trophies
- 📍 Status (In Progress/Completed)

**Command:** `/add-trophy-order`

### 🔧 New Commands (14 total)

**Replaced single `/add-order` with three specialized commands:**
- `/add-ranked-order` - For Ranked Boost orders
- `/add-prestige-order` - For Prestige Boost orders
- `/add-trophy-order` - For Trophy Boost orders

**Other commands remain the same:**
- `/send`, `/dm`, `/announce` - Messaging
- `/prices`, `/ranked-prices`, `/update-price` - Price management
- `/complete-order`, `/list-orders` - Order tracking
- `/stats`, `/dashboard`, `/setup-orders-channel` - Statistics

### 📡 Webhook Updates

Webhook now intelligently handles different service types based on the `service` field:

**For Ranked Boost:**
```json
{
  "service": "Ranked Boost",
  "method": "Boost",
  "from_rank": "Legendary I",
  "to_rank": "Master I",
  "total_maxed_brawlers": 49
}
```

**For Prestige Boost:**
```json
{
  "service": "Prestige Boost",
  "brawler": "Rico",
  "choice": "Customer choice"
}
```

**For Trophy Boost:**
```json
{
  "service": "Trophy Boost",
  "brawler": "Colt",
  "from_trophies": 750,
  "to_trophies": 1000
}
```

### ✅ Status Field Restored
- Status field is now displayed in all order embeds
- Shows "⏳ In Progress" or "✅ Completed"
- Properly tracked in order list command

### 🎨 Service Emojis
Automatic emoji selection based on service type:
- 🥇 Ranked Boost
- 💎 Prestige Boost
- 🏆 Trophy Boost
- 📈 Bulk Trophies
- 🔥 Winstreak
- ⚡ Custom

### 🔒 Power 11 Validation
- **Prestige Boost:** Power 11 automatically set to "Yes" (mandatory)
- **Trophy Boost:** Power 11 automatically set to "Yes" (mandatory)
- **Ranked Boost:** Tracks total count of Power 11 brawlers

---

## Version 2.0 - English Update (November 11, 2025)
- All bot text translated to English
- Basic order format with generic fields
- Initial webhook implementation

## Version 1.0 - Initial Release
- Discord slash commands
- Price management
- Basic order tracking
