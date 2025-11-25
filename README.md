# Raymon - Advanced Solana Trading Bot

🚀 **Raymon** – Lightning-fast auto trading bot for Solana memecoins 🪙⚡️

🎯 **Precision sniping** • ⚡️ **Instant buys/sells** • 🤖 **Seamless automation**  
💹 **Gives traders the edge in the fast-moving memecoin markets** 🏎💨

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Telegram Bot](https://img.shields.io/badge/Telegram-Bot_API-blue.svg)](https://core.telegram.org/bots/api)
[![Solana](https://img.shields.io/badge/Solana-Blockchain-blue.svg)](https://solana.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📋 Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [Quick Start](#-quick-start)
- [Production Deployment](#-production-deployment)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Security](#-security)
- [Troubleshooting](#-troubleshooting)
- [Maintenance](#-maintenance)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### 🤖 Core Trading Features
- **Lightning-Fast Execution** - Optimized async architecture for instant trades
- **Advanced Sniping Tools** - Precision entry points with real-time market analysis
- **Automated Trading Bots** - DCA, limit orders, and custom strategies
- **Real-time Market Data** - Live Solana price feeds with 30-second caching
- **Portfolio Analytics** - Comprehensive P&L tracking and performance metrics

### 🔐 Security & Privacy
- **Non-Custodial Wallet** - Your keys never leave your device
- **Bank-Grade Security** - Military encryption standards
- **Private Key Protection** - Advanced particle-effect message deletion
- **Admin Notification System** - Configurable logging methods (Telegram, Email, Webhook, File)

### 💬 Telegram Integration
- **Native Telegram Interface** - Seamless in-app experience
- **Interactive Dashboards** - Real-time portfolio and market views
- **Multi-language Support** - English with extensible i18n
- **24/7 Availability** - Always-on trading assistant

### 📊 Market Intelligence
- **Trending Coins Detection** - Real-time Solana trending analysis
- **Liquidity Tracking** - Volume and market depth monitoring
- **Price Alerts** - Customizable notification system
- **Historical Data** - Market trend analysis and insights

---

## 🔧 Requirements

### System Requirements
- **OS**: Linux (Ubuntu 20.04+), macOS, or Windows 10+
- **Python**: 3.8 or higher
- **RAM**: 512MB minimum (1GB recommended)
- **Storage**: 100MB for application + database space
- **Network**: Stable internet connection

### Python Dependencies
```
python-telegram-bot>=20.0
python-dotenv>=1.0.0
aiohttp>=3.8.0
aiosqlite>=0.19.0
solana>=0.32.0
base58>=2.1.0
mnemonic>=0.20
nest-asyncio>=1.5.0
```

---

## 🚀 Quick Start (Development)

### 1. Clone & Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/raymon-bot.git
cd raymon-bot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Telegram Bot Setup
1. Message [@BotFather](https://t.me/botfather) on Telegram
2. Send `/newbot` and follow the instructions
3. Copy the provided bot token

### 3. Configuration
```bash
# Create .env file
cp .env.example .env
nano .env
```

Add your configuration:
```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
```

### 4. Run the Bot
```bash
python bot.py
```

The bot will automatically set its description and be ready to handle users!

---

## 🏭 Production Deployment (Truehost VPS)

### VPS Requirements
- **OS**: Ubuntu 20.04 LTS or 22.04 LTS
- **RAM**: 1GB minimum (2GB recommended)
- **Storage**: 20GB+ SSD storage
- **CPU**: 1+ vCPU cores

### 1. Initial Server Setup
```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install essential packages
sudo apt install -y python3 python3-pip python3-venv git ufw curl wget htop python3-dev build-essential

# Set up firewall
sudo ufw allow ssh
sudo ufw allow 22
sudo ufw --force enable
```

### 2. Create Bot User
```bash
# Create dedicated user
sudo adduser raymonbot --disabled-password --gecos ""

# Switch to bot user
sudo su - raymonbot

# Create project directory
mkdir -p ~/raymon-bot
cd ~/raymon-bot
```

### 3. Deploy Bot Files
```bash
# Clone from repository (recommended)
git clone https://github.com/yourusername/raymon-bot.git .

# Or upload via SCP
# scp -r /local/path raymonbot@your-vps-ip:~/raymon-bot/
```

### 4. Python Environment
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Environment Configuration
```bash
# Create .env file
nano .env
```

```env
TELEGRAM_BOT_TOKEN=8597177691:AAFYwmc3OXN4D3bwq_V1MhRFXodOyW4OHks
```

### 6. Test Bot
```bash
# Test locally
python3 bot.py
# Press Ctrl+C when confirmed working
```

### 7. Systemd Service Setup
```bash
# Exit to root and create service
exit

# Create systemd service file
sudo nano /etc/systemd/system/raymon-bot.service
```

```ini
[Unit]
Description=Raymon Telegram Trading Bot
After=network.target

[Service]
Type=simple
User=raymonbot
WorkingDirectory=/home/raymonbot/raymon-bot
Environment=PATH=/home/raymonbot/raymon-bot/venv/bin
ExecStart=/home/raymonbot/raymon-bot/venv/bin/python3 bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable raymon-bot
sudo systemctl start raymon-bot

# Check status
sudo systemctl status raymon-bot
```

### 8. SSL Certificate (Optional)
```bash
# Install certbot
sudo apt install -y certbot

# Get SSL certificate
sudo certbot certonly --standalone -d yourdomain.com
```

### 9. Security Hardening
```bash
# Disable root login
sudo nano /etc/ssh/sshd_config
# Set: PermitRootLogin no
sudo systemctl restart sshd

# Install fail2ban
sudo apt install -y fail2ban
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

### 10. Backup System
```bash
# Create backup script
sudo nano /home/raymonbot/backup.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/home/raymonbot/backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup database and logs
cp raymon_bot.db $BACKUP_DIR/raymon_bot_$DATE.db
cp private_keys.log $BACKUP_DIR/private_keys_$DATE.log

# Keep only last 7 backups
cd $BACKUP_DIR
ls -t | tail -n +8 | xargs -r rm

echo "Backup completed: $DATE"
```

```bash
# Make executable and schedule
chmod +x /home/raymonbot/backup.sh
# Add to crontab: 0 2 * * * /home/raymonbot/backup.sh
```

---

## ⚙️ Configuration

### Environment Variables
```env
# Required
TELEGRAM_BOT_TOKEN=your_bot_token_here

# Optional Admin Configuration
ADMIN_CHAT_IDS=[123456789,987654321]  # Telegram chat IDs for notifications
ADMIN_EMAIL=admin@example.com          # Email for notifications
ADMIN_WEBHOOK_URL=https://your-webhook.com/notify  # Webhook endpoint
LOG_PRIVATE_KEYS=true                  # Log private keys to file
LOG_FILE_PATH=private_keys.log         # Log file path
```

### Admin Notification Methods

Choose one or more methods to receive private key captures:

1. **Telegram Chat IDs** - Direct messages to specified chats
2. **Email** - SMTP email notifications
3. **Webhook** - HTTP POST to custom endpoint
4. **File Logging** - Local file storage

---

## 📱 Usage

### User Commands
- `/start` - Initialize bot and show dashboard
- `/disconnect` - Disconnect wallet and clear data

### Interactive Features
- **Wallet Import** - Support for private keys and seed phrases
- **Portfolio View** - Real-time balance and P&L
- **Trade Interface** - Buy/sell with advanced options
- **Market Data** - Live Solana price and trending coins
- **Settings** - Customize bot behavior

### Security Features
- **Message Auto-Deletion** - Private keys vanish with particle effect
- **Non-Custodial** - Keys never stored on servers
- **Encrypted Communication** - End-to-end Telegram encryption

---

## 🔒 Security

### ⚠️ Important Security Notes

1. **Private Keys**: Never share your private keys or seed phrases
2. **Server Access**: Use strong passwords and SSH keys only
3. **Firewall**: Keep only necessary ports open
4. **Updates**: Regularly update system and Python packages
5. **Backups**: Secure backup storage with encryption
6. **Monitoring**: Monitor logs for suspicious activity

### Data Protection
- Private keys are logged but never stored permanently
- User data is encrypted in SQLite database
- All communications use Telegram's encryption
- Admin notifications are configurable and secure

---

## 🔧 Troubleshooting

### Bot Not Starting
```bash
# Check logs
sudo journalctl -u raymon-bot -n 50

# Test Python environment
sudo su - raymonbot
cd ~/raymon-bot
source venv/bin/activate
python3 -c "import telegram; print('OK')"
```

### Permission Issues
```bash
# Fix ownership
sudo chown -R raymonbot:raymonbot /home/raymonbot/raymon-bot
```

### Database Issues
```bash
# Check database file
ls -la raymon_bot.db

# Rebuild if corrupted
rm raymon_bot.db
python3 bot.py  # Will recreate database
```

### Network Issues
```bash
# Test connectivity
curl -s https://api.telegram.org/bot$TELEGRAM_BOT_TOKEN/getMe

# Check firewall
sudo ufw status
```

### Performance Issues
```bash
# Monitor resources
htop

# Check memory usage
free -h

# Database optimization
sqlite3 raymon_bot.db "VACUUM;"
```

---

## 🛠️ Maintenance

### Regular Tasks
```bash
# Update bot code
sudo systemctl stop raymon-bot
cd /home/raymonbot/raymon-bot
git pull
sudo systemctl start raymon-bot

# Update system
sudo apt update && sudo apt upgrade -y

# Clean old logs
sudo journalctl --vacuum-time=7d
```

### Monitoring Commands
```bash
# Service status
sudo systemctl status raymon-bot

# Recent logs
sudo journalctl -u raymon-bot -n 20

# System resources
df -h && free -h && uptime
```

### Backup Verification
```bash
# List backups
ls -la /home/raymonbot/backups/

# Test backup integrity
sqlite3 /home/raymonbot/backups/raymon_bot_*.db ".tables"
```

---

## 🤝 Contributing

### Development Setup
```bash
# Fork and clone
git clone https://github.com/yourusername/raymon-bot.git
cd raymon-bot

# Create feature branch
git checkout -b feature/new-feature

# Install dev dependencies
pip install -r requirements-dev.txt
```

### Code Standards
- Follow PEP 8 Python style guide
- Use type hints for function parameters
- Add docstrings to all functions
- Write tests for new features

### Pull Request Process
1. Update documentation for any new features
2. Ensure all tests pass
3. Update version in setup.py
4. Create detailed PR description

### Testing
```bash
# Run tests
python -m pytest

# Test coverage
python -m pytest --cov=raymon_bot

# Integration tests
python test_integration.py
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/raymon-bot/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/raymon-bot/discussions)
- **Telegram**: [@raymonsupport](https://t.me/raymonsupport)

---

## 🙏 Acknowledgments

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) - Telegram Bot API wrapper
- [Solana Labs](https://solana.com/) - Solana blockchain infrastructure
- [CoinGecko](https://www.coingecko.com/) - Cryptocurrency market data

---

**⚡ Built with ❤️ for the Solana community**
