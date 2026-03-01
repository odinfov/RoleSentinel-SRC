import discord

class BotConfig:
    """All configurable settings for the bot"""
    
    # Role settings
    ROLE_ID = 1468116707204665498  # The ID of the role to assign
    
    # Logging
    ENABLE_LOGGING = True
    LOG_FILE = "bot.log"
    
    # Features
    AUTO_REMOVE_ON_PFP_ADD = True  # Remove role when user adds profile pic
    SKIP_BOTS = True  # Don't assign role to bots change it from true to flase i you want to assign role to bots as well
    
    TARGET_STATUSES = [discord.Status.online, discord.Status.idle, discord.Status.dnd]

