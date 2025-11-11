# Webhook Integration Guide

## Webhook URL

Your webhook server listens on port 8080. To integrate with your website, use this URL:

```
https://YOUR-REPL-URL:8080/webhook/order
```

To get your Replit URL, click "Webview" and copy the URL, then add `:8080/webhook/order`

## Security (Optional but Recommended)

To secure your webhook, you can configure a secret in Replit environment variables:

1. Add a `WEBHOOK_SECRET` variable in Replit Secrets (e.g., `my-secure-secret-123`)
2. Include this secret in your requests with the `Authorization: Bearer your-secret` header

If no secret is configured, the webhook will accept all requests (useful for testing).

## Request Format

Send a POST request with the appropriate JSON format based on service type:

### For Ranked Boost Orders:
```json
{
  "order_number": "278710",
  "user_email": "darkassassin",
  "service": "Ranked Boost",
  "method": "Boost",
  "from_rank": "Legendary I",
  "to_rank": "Master I",
  "total_maxed_brawlers": 49,
  "additional_info": "ASAP please"
}
```

### For Prestige Boost Orders:
```json
{
  "order_number": "713941",
  "user_email": "hugo_c_moi",
  "service": "Prestige Boost",
  "brawler": "Rico",
  "choice": "Customer choice",
  "additional_info": "En moins d'une semaine stp"
}
```

### For Trophy Boost Orders:
```json
{
  "order_number": "123456",
  "user_email": "player123",
  "service": "Trophy Boost",
  "brawler": "Colt",
  "from_trophies": 750,
  "to_trophies": 1000,
  "additional_info": "Need help fast"
}
```

**Required headers (if WEBHOOK_SECRET is configured):**
```
Content-Type: application/json
Authorization: Bearer your-secret
```

**Common fields (all services):**
- `order_number`: Order ID (required)
- `user_email`: Customer email or Discord username (required)
- `service`: Service type (required) - "Ranked Boost", "Trophy Boost", or "Prestige Boost"
- `additional_info`: Any additional notes (optional)

**Ranked Boost specific fields:**
- `method`: "Boost" or "Carry" (required)
- `from_rank`: Starting rank (required)
- `to_rank`: Target rank (required)
- `total_maxed_brawlers`: Total Power 11 brawlers count (required)

**Prestige Boost specific fields:**
- `brawler`: Brawler name (required)
- `choice`: "Our choice" or "Customer choice" (required)
- Power 11 is automatically set to "Yes"

**Trophy Boost specific fields:**
- `brawler`: Brawler name (required)
- `from_trophies`: Starting trophies (required)
- `to_trophies`: Target trophies (required)
- Power 11 is automatically set to "Yes"

## Exemple d'Intégration (JavaScript)

### Avec fetch API

```javascript
async function sendOrderToDiscord(orderData) {
  try {
    const response = await fetch('https://VOTRE-REPL-URL:8080/webhook/order', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer VOTRE-SECRET-ICI'
      },
      body: JSON.stringify({
        order_number: orderData.orderNumber,
        user_email: orderData.userEmail,
        service: orderData.service
      })
    });
    
    const result = await response.json();
    console.log('Commande envoyée à Discord:', result);
    return result;
  } catch (error) {
    console.error('Erreur lors de l\'envoi à Discord:', error);
  }
}

// Exemple d'utilisation
sendOrderToDiscord({
  orderNumber: 'BS-12345',
  userEmail: 'client@example.com',
  service: 'Trophy Boost'
});
```

### Avec Netlify Functions

Si votre site est sur Netlify, créez une fonction serverless:

```javascript
// netlify/functions/create-order.js
exports.handler = async (event, context) => {
  const orderData = JSON.parse(event.body);
  
  // Envoyer à Discord
  await fetch('https://VOTRE-REPL-URL:8080/webhook/order', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': 'Bearer VOTRE-SECRET-ICI'
    },
    body: JSON.stringify({
      order_number: orderData.orderNumber,
      user_email: orderData.userEmail,
      service: orderData.service
    })
  });
  
  return {
    statusCode: 200,
    body: JSON.stringify({ success: true })
  };
};
```

## Réponse du Serveur

En cas de succès:
```json
{
  "status": "success",
  "order_number": "BS-12345"
}
```

En cas d'erreur:
```json
{
  "status": "error",
  "message": "Description de l'erreur"
}
```

## Configuration dans Discord

1. Utilisez `/setup-orders-channel #nom-du-canal` pour configurer le canal où les threads seront créés
2. Le bot créera automatiquement un thread pour chaque nouvelle commande
3. Les admins seront mentionnés dans le thread (si configuré)

## Que se Passe-t-il Automatiquement?

Quand une commande arrive via webhook:
1. ✅ La commande est enregistrée dans `data.json`
2. ✅ Un thread Discord est créé automatiquement
3. ✅ Les statistiques sont mises à jour
4. ✅ Les admins sont notifiés (si rôle admin configuré)
5. ✅ Un embed stylé est affiché avec les détails de la commande

## Test du Webhook

Vous pouvez tester avec curl:

```bash
# Sans authentification (si WEBHOOK_SECRET n'est pas configuré)
curl -X POST https://VOTRE-REPL-URL:8080/webhook/order \
  -H "Content-Type: application/json" \
  -d '{
    "order_number": "TEST-001",
    "user_email": "test@example.com",
    "service": "Trophy Boost"
  }'

# Avec authentification (recommandé)
curl -X POST https://VOTRE-REPL-URL:8080/webhook/order \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer VOTRE-SECRET-ICI" \
  -d '{
    "order_number": "TEST-001",
    "user_email": "test@example.com",
    "service": "Trophy Boost"
  }'
```
