import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.guilds = True
intents.presences = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Configuration
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
ROLE_ID = int(os.getenv("ROLE_ID", 1468116707204665498))  # Role ID to assign
GUILD_ID = int(os.getenv("GUILD_ID", 1133724891997290557))  # Your server ID

assigned_at_startup = False

@bot.event
async def on_ready():
    global assigned_at_startup
    print(f'{bot.user} has connected to Discord!')
    
    if not assigned_at_startup:
        await assign_no_pfp_users()
        assigned_at_startup = True

async def assign_no_pfp_users():
    """Check for online users without PFP and assign role (runs once at startup)"""
    if GUILD_ID == 0:
        print("Please set GUILD_ID in .env file")
        return
    
    guild = bot.get_guild(GUILD_ID)
    if not guild:
        print(f"Guild with ID {GUILD_ID} not found")
        return
    
    role = guild.get_role(ROLE_ID)
    if not role:
        print(f"Role with ID {ROLE_ID} not found in guild")
        return
    
    assigned_count = 0
    skipped_count = 0
    

    for member in guild.members:

        if member.bot or role in member.roles:
            skipped_count += 1
            continue
        
        if member.status != discord.Status.offline and member.avatar is None:
            try:
                await member.add_roles(role)
                print(f"✓ Assigned role to {member.name} (Status: {member.status})")
                assigned_count += 1
            except discord.Forbidden:
                print(f"✗ Cannot assign role to {member.name} - insufficient permissions")
            except Exception as e:
                print(f"✗ Error assigning role to {member.name}: {e}")
    
    print(f"\n=== Assignment Complete ===")
    print(f"Assigned to: {assigned_count} users")
    print(f"Skipped: {skipped_count} users (already have role or are bots)")

@bot.command(name="check_pfp")
@commands.has_permissions(administrator=True)
async def check_pfp(ctx):
    """Manually trigger the check for users without PFP"""
    await assign_no_pfp_users()
    await ctx.send("✓ Checked all online users and assigned roles to those without PFP")

@bot.command(name="remove_no_pfp")
@commands.has_permissions(administrator=True)
async def remove_no_pfp(ctx):
    """Remove the role from all users"""
    guild = ctx.guild
    role = guild.get_role(ROLE_ID)
    
    if not role:
        await ctx.send(f"Role with ID {ROLE_ID} not found")
        return
    
    count = 0
    for member in role.members:
        try:
            await member.remove_roles(role)
            count += 1
        except discord.Forbidden:
            pass
    
    await ctx.send(f"✓ Removed role from {count} users")

@bot.event
async def on_member_update(before, after):
    """Handle when a member updates (e.g., adds profile picture)"""
    guild = after.guild
    role = guild.get_role(ROLE_ID)
    
    if not role:
        return
    
    if before.avatar is None and after.avatar is not None and role in after.roles:
        try:
            await after.remove_roles(role)
            print(f"Removed role from {after.name} - user added PFP")
        except discord.Forbidden:
            pass

bot.run(DISCORD_TOKEN)
