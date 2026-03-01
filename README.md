# RoleSentinel

A lightweight and efficient Discord bot that automatically assigns a specific role to members who:
- Appear suspicious or have newly created accounts.
- Do not have a profile picture (default avatar users).

## Features
- **Account Age Verification**: Detects accounts that were created very recently and takes action by assigning them a designated role.
- **Default Avatar Detection**: Automatically flags users who haven't uploaded a custom profile picture and assigns them a required role.
- **Lightweight & Efficient**: Works quietly in the background without heavy resource consumption, providing continuous security.

## How to Use

1. **Clone the repository**:
   ```bash
   git clone https://github.com/odinfov/RoleSentinel-SRC.git
   cd RoleSentinel-SRC
   ```

2. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the Bot**:
   - Make sure you have a `.env` file in the root directory and add your bot token:
     ```env
     BOT_TOKEN=your_discord_bot_token_here
     ```
   - Update `config.py` with your preferred settings (e.g., account age limit, specific role IDs to be assigned).

4. **Run the bot**:
   ```bash
   python bot.py
   ```

## Support
If you face any issues while setting up or operating the bot, contact the developer here:
[Join Support Server](https://discord.gg/3xjw8snjnB)

## Developer Guidelines & Discord ToS Compliance
RoleSentinel has been specifically designed to strictly follow all **Discord Developer Guidelines** and **Terms of Service**, protecting the developer from account bans or bot suspensions:
- **Privacy & Data Minimization**: The bot does not scrape, log, or store sensitive user data. It dynamically checks the user's account creation date and avatar metadata upon joining.
- **Rate Limits & API Safety**: The bot's logic handles events natively and adheres to Discord API rate limits, ensuring no automation abuse.
- **Legitimate Intent Usage**: The bot relies on officially approved Discord Intents (Server Members Intent) exactly as intended by Discord, exclusively to monitor `on_member_join` events.
- **Transparency**: This bot fulfills common moderation necessities without exploiting any bugs, hidden features, or unofficial endpoints.

## Copyright
© 2024 odinfov. All rights reserved.
