import discord
from discord.ext import commands
from discord import app_commands
import json
import os
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

def load_data():
    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {
            "prices": {
                "ranked": {
                    "Bronze I → Bronze II": "€0.5",
                    "Bronze II → Bronze III": "€0.5",
                    "Bronze III → Silver I": "€0.5",
                    "Silver I → Silver II": "€1",
                    "Silver II → Silver III": "€1",
                    "Silver III → Gold I": "€1",
                    "Gold I → Gold II": "€1.5",
                    "Gold II → Gold III": "€1.5",
                    "Gold III → Diamond I": "€1.5",
                    "Diamond I → Diamond II": "€2",
                    "Diamond II → Diamond III": "€2",
                    "Diamond III → Mythic I": "€2.5",
                    "Mythic I → Mythic II": "€4",
                    "Mythic II → Mythic III": "€5",
                    "Mythic III → Legendary I": "€6",
                    "Legendary I → Legendary II": "€12",
                    "Legendary II → Legendary III": "€15",
                    "Legendary III → Master I": "€17",
                    "Master I → Master II": "€42",
                    "Master II → Master III": "€60"
                },
                "trophy": {
                    "0 → 750": "€1 per 50 trophies",
                    "750 → 1000": "€3 per 50 trophies"
                },
                "prestige": {
                    "Our choice": "€37",
                    "Customer choice": "Custom quote"
                },
                "bulk": "Custom quote",
                "winstreak": "Custom quote",
                "custom": "Custom quote"
            },
            "orders": {},
            "settings": {
                "orders_processing_channel_id": None,
                "orders_completed_channel_id": None
            }
        }

def save_data(data):
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

data = load_data()

SERVICE_EMOJIS = {
    "ranked": "🥇",
    "trophy": "🏆",
    "prestige": "💎",
    "bulk": "📈",
    "winstreak": "🔥",
    "custom": "⚡"
}

def get_service_emoji(service):
    service_lower = service.lower()
    for key, emoji in SERVICE_EMOJIS.items():
        if key in service_lower:
            return emoji
    return "📋"

@bot.event
async def on_ready():
    logger.info(f'{bot.user} is connected and ready!')
    logger.info(f'Bot ID: {bot.user.id}')
    logger.info(f'Connected to {len(bot.guilds)} server(s)')
    try:
        synced = await bot.tree.sync()
        logger.info(f"✅ Synced {len(synced)} slash commands")
    except Exception as e:
        logger.error(f"❌ Sync error: {e}")

# ========== COMMANDES DE COMMUNICATION ==========

@bot.tree.command(name="send", description="Send a message to a channel")
@app_commands.describe(channel="The channel", message="The message")
async def send_message(interaction: discord.Interaction, channel: discord.TextChannel, message: str):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    await channel.send(message)
    await interaction.response.send_message(f"✅ Message sent to {channel.mention}", ephemeral=True)

@bot.tree.command(name="dm", description="Send a DM to a user")
@app_commands.describe(user="The user", message="The message")
async def dm_user(interaction: discord.Interaction, user: discord.Member, message: str):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    try:
        await user.send(message)
        await interaction.response.send_message(f"✅ DM sent to {user.mention}", ephemeral=True)
    except:
        await interaction.response.send_message(f"❌ Cannot send DM to this user", ephemeral=True)

@bot.tree.command(name="announce", description="Create an announcement")
@app_commands.describe(title="Title", message="Message", channel="Channel (optional)")
async def announce(interaction: discord.Interaction, title: str, message: str, channel: discord.TextChannel = None):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    embed = discord.Embed(
        title=f"📢 {title}",
        description=message,
        color=0x4a9eff,
        timestamp=datetime.now()
    )
    embed.set_footer(text="Brawl Stars Boost & Carry")
    
    target = channel if channel else interaction.channel
    await target.send(embed=embed)
    await interaction.response.send_message(f"✅ Announcement sent to {target.mention}", ephemeral=True)

# ========== COMMANDES DE PRIX ==========

@bot.tree.command(name="prices", description="Display all prices")
async def show_prices(interaction: discord.Interaction):
    embed = discord.Embed(
        title="💰 Our Prices",
        description="Professional pricing for our boost services",
        color=0x4a9eff
    )
    
    embed.add_field(
        name="🏆 Trophy Boost",
        value=f"• 0 → 750: {data['prices']['trophy']['0 → 750']}\n• 750 → 1000: {data['prices']['trophy']['750 → 1000']}",
        inline=False
    )
    
    embed.add_field(
        name="💎 Prestige",
        value=f"• Our choice: {data['prices']['prestige']['Our choice']}\n• Customer choice: {data['prices']['prestige']['Customer choice']}",
        inline=False
    )
    
    ranked_sample = list(data['prices']['ranked'].items())[:5]
    ranked_text = "\n".join([f"• {k}: {v}" for k, v in ranked_sample])
    ranked_text += f"\n... and {len(data['prices']['ranked']) - 5} more ranks"
    
    embed.add_field(
        name="🥇 Ranked Boost (sample)",
        value=ranked_text,
        inline=False
    )
    
    embed.add_field(
        name="📈 Other Services",
        value=f"• Bulk Trophies: {data['prices']['bulk']}\n• Winstreak: {data['prices']['winstreak']}\n• Custom: {data['prices']['custom']}",
        inline=False
    )
    
    embed.set_footer(text="Use /ranked-prices for complete ranked pricing")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="ranked-prices", description="All Ranked Boost prices")
async def ranked_prices(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🥇 Ranked Boost - Complete Prices",
        description="All prices for ranked boost",
        color=0x4a9eff
    )
    
    ranked_text = "\n".join([f"• {k}: **{v}**" for k, v in data['prices']['ranked'].items()])
    
    if len(ranked_text) > 1024:
        chunks = [ranked_text[i:i+1024] for i in range(0, len(ranked_text), 1024)]
        for i, chunk in enumerate(chunks):
            embed.add_field(name=f"Prices (part {i+1})", value=chunk, inline=False)
    else:
        embed.add_field(name="Prices", value=ranked_text, inline=False)
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="update-price", description="Update a price")
@app_commands.describe(
    service="Service (ranked/trophy/prestige/bulk/winstreak/custom)", 
    item="Specific item", 
    new_price="New price"
)
async def update_price(interaction: discord.Interaction, service: str, item: str, new_price: str):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    if service in data['prices']:
        if isinstance(data['prices'][service], dict):
            if item in data['prices'][service]:
                data['prices'][service][item] = new_price
                save_data(data)
                await interaction.response.send_message(f"✅ Updated: {service} - {item} = {new_price}", ephemeral=True)
            else:
                await interaction.response.send_message(f"❌ Item '{item}' not found", ephemeral=True)
        else:
            data['prices'][service] = new_price
            save_data(data)
            await interaction.response.send_message(f"✅ Updated: {service} = {new_price}", ephemeral=True)
    else:
        await interaction.response.send_message(f"❌ Service '{service}' not found", ephemeral=True)

# ========== CONFIGURATION ==========

@bot.tree.command(name="setup-channels", description="Configure order channels")
@app_commands.describe(
    processing="Channel for orders in progress",
    completed="Channel for completed orders"
)
async def setup_channels(
    interaction: discord.Interaction, 
    processing: discord.TextChannel,
    completed: discord.TextChannel
):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    data['settings']['orders_processing_channel_id'] = processing.id
    data['settings']['orders_completed_channel_id'] = completed.id
    save_data(data)
    
    await interaction.response.send_message(
        f"✅ Channels configured:\n• Processing: {processing.mention}\n• Completed: {completed.mention}", 
        ephemeral=True
    )

# ========== GESTION DES COMMANDES ==========

def create_order_embed(order, status="in_progress"):
    """Crée un embed pour une commande"""
    color = 0x4a9eff if status == "in_progress" else 0x00d4aa
    
    embed = discord.Embed(
        title="🚀 BOOST ORDER",
        color=color
    )
    
    service_emoji = get_service_emoji(order.get('service', ''))
    status_emoji = "⏳" if status == "in_progress" else "✅"
    status_text = "IN PROGRESS" if status == "in_progress" else "COMPLETED"
    
    embed.add_field(name="🎫 Order Number", value=f"#{order['order_number']}", inline=True)
    embed.add_field(name="📋 Service", value=f"{service_emoji} {order['service']}", inline=True)
    embed.add_field(name="📊 Status", value=f"{status_emoji} {status_text}", inline=True)
    
    embed.add_field(name="\u200b", value="\u200b", inline=False)
    
    embed.add_field(name="💬 Discord User", value=order['user'], inline=True)
    
    # Détails selon le service
    if 'method' in order:
        embed.add_field(name="⚙️ Method", value=order['method'], inline=True)
    if 'from_rank' in order:
        embed.add_field(name="📈 From", value=order['from_rank'], inline=True)
        embed.add_field(name="🎯 To", value=order['to_rank'], inline=True)
    if 'total_maxed_brawlers' in order:
        embed.add_field(name="💪 Power 11 Brawlers", value=str(order['total_maxed_brawlers']), inline=True)
    if 'brawler' in order and order['brawler'] != 'N/A':
        embed.add_field(name="🎮 Brawler", value=order['brawler'], inline=True)
    if 'from_trophies' in order:
        embed.add_field(name="📊 From Trophies", value=str(order['from_trophies']), inline=True)
        embed.add_field(name="🏆 To Trophies", value=str(order['to_trophies']), inline=True)
    if 'choice' in order:
        embed.add_field(name="🎯 Choice", value=order['choice'], inline=True)
    
    if order.get('additional_info'):
        embed.add_field(name="\u200b", value="\u200b", inline=False)
        embed.add_field(name="📌 Additional Info", value=order['additional_info'], inline=False)
    
    created_time = datetime.fromisoformat(order['created_at']).strftime('%d/%m/%Y at %H:%M')
    footer_text = f"Created: {created_time}"
    
    if status == "completed" and 'completed_at' in order:
        completed_time = datetime.fromisoformat(order['completed_at']).strftime('%d/%m/%Y at %H:%M')
        footer_text += f" • Completed: {completed_time}"
    
    embed.set_footer(text=footer_text)
    
    return embed

@bot.tree.command(name="add-order", description="Add a new order")
@app_commands.describe(
    order_number="Order number",
    user="Discord user",
    service="Service type",
    details="Order details (JSON format or description)"
)
async def add_order(
    interaction: discord.Interaction,
    order_number: str,
    user: discord.Member,
    service: str,
    details: str = ""
):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    if not data['settings']['orders_processing_channel_id']:
        await interaction.response.send_message("❌ Please configure channels with /setup-channels first!", ephemeral=True)
        return
    
    order = {
        "order_number": order_number,
        "user": str(user),
        "user_id": user.id,
        "service": service,
        "status": "in_progress",
        "created_at": datetime.now().isoformat(),
        "additional_info": details
    }
    
    # Envoi dans le canal processing
    channel = bot.get_channel(data['settings']['orders_processing_channel_id'])
    if channel:
        embed = create_order_embed(order, "in_progress")
        message = await channel.send(embed=embed)
        
        # Sauvegarde l'ID du message pour pouvoir le retrouver
        order['message_id'] = message.id
        data['orders'][order_number] = order
        save_data(data)
        
        await interaction.response.send_message(
            f"✅ Order #{order_number} added for {user.mention} in {channel.mention}", 
            ephemeral=True
        )
    else:
        await interaction.response.send_message("❌ Processing channel not found!", ephemeral=True)

@bot.tree.command(name="complete-order", description="Mark an order as completed")
@app_commands.describe(order_number="Order number")
async def complete_order(interaction: discord.Interaction, order_number: str):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    if order_number not in data['orders']:
        await interaction.response.send_message(f"❌ Order #{order_number} not found", ephemeral=True)
        return
    
    order = data['orders'][order_number]
    
    if order['status'] == 'completed':
        await interaction.response.send_message(f"❌ Order #{order_number} is already completed", ephemeral=True)
        return
    
    # Récupère les canaux
    processing_channel = bot.get_channel(data['settings']['orders_processing_channel_id'])
    completed_channel = bot.get_channel(data['settings']['orders_completed_channel_id'])
    
    if not processing_channel or not completed_channel:
        await interaction.response.send_message("❌ Channels not configured properly!", ephemeral=True)
        return
    
    # Supprime le message du canal processing
    try:
        if 'message_id' in order:
            old_message = await processing_channel.fetch_message(order['message_id'])
            await old_message.delete()
    except:
        pass
    
    # Met à jour la commande
    order['status'] = 'completed'
    order['completed_at'] = datetime.now().isoformat()
    
    # Envoie dans le canal completed
    embed = create_order_embed(order, "completed")
    new_message = await completed_channel.send(embed=embed)
    order['message_id'] = new_message.id
    
    data['orders'][order_number] = order
    save_data(data)
    
    await interaction.response.send_message(
        f"✅ Order #{order_number} completed and moved to {completed_channel.mention}", 
        ephemeral=True
    )

@bot.tree.command(name="view-order", description="View order details")
@app_commands.describe(order_number="Order number")
async def view_order(interaction: discord.Interaction, order_number: str):
    if order_number not in data['orders']:
        await interaction.response.send_message(f"❌ Order #{order_number} not found", ephemeral=True)
        return
    
    order = data['orders'][order_number]
    embed = create_order_embed(order, order['status'])
    await interaction.response.send_message(embed=embed, ephemeral=True)

@bot.tree.command(name="list-orders", description="List all orders")
@app_commands.describe(status="Filter by status (in_progress/completed)")
async def list_orders(interaction: discord.Interaction, status: str = None):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("❌ No permission!", ephemeral=True)
        return
    
    orders = data['orders'].values()
    
    if status:
        orders = [o for o in orders if o['status'] == status]
    
    if not orders:
        await interaction.response.send_message("No orders found.", ephemeral=True)
        return
    
    embed = discord.Embed(
        title=f"📋 Orders {f'({status})' if status else ''}",
        color=0x4a9eff,
        timestamp=datetime.now()
    )
    
    for order in list(orders)[-10:]:
        status_emoji = "✅" if order['status'] == 'completed' else "⏳"
        embed.add_field(
            name=f"{status_emoji} #{order['order_number']}",
            value=f"**{order['service']}**\nUser: {order['user']}\nStatus: {order['status']}",
            inline=True
        )
    
    total = len(list(data['orders'].values()))
    in_progress = len([o for o in data['orders'].values() if o['status'] == 'in_progress'])
    completed = len([o for o in data['orders'].values() if o['status'] == 'completed'])
    
    embed.set_footer(text=f"Total: {total} | In Progress: {in_progress} | Completed: {completed}")
    
    await interaction.response.send_message(embed=embed)

# Démarrage du bot
if __name__ == "__main__":
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        logger.error("❌ DISCORD_BOT_TOKEN not found!")
        exit(1)
    
    bot.run(token)