#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

echo "===================================================="
echo " Starting aaPanel Installation & Server Hardening"
echo "===================================================="

# 1. Update System Packages
echo "[*] Updating system packages..."
sudo apt update && sudo apt upgrade -y

# 2. Install Required Dependencies
echo "[*] Installing dependencies..."
sudo apt install -y curl wget sudo ufw

# 3. Install aaPanel (Official Ubuntu Silent Script)
echo "[*] Installing aaPanel..."
URL="https://www.aapanel.com/script/install_ubuntu_en.sh"
if wget -O install.sh $URL; then
    # Running the installer with automatic 'yes' for defaults
    echo "y" | sudo bash install.sh
else
    echo "[!] Failed to download aaPanel installer script."
    exit 1
fi

# 4. Configure Firewall (UFW) for aaPanel & Cloudflare
echo "[*] Configuring UFW Firewall Security..."
sudo ufw default deny incoming
sudo ufw default allow outgoing

# Allow standard web traffic (Cloudflare IPs will hit these)
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Allow SSH (Change 22 if you use a custom port)
sudo ufw allow 22/tcp

# Open aaPanel Default Ports (Make sure to update if you change them inside the panel)
sudo ufw allow 7800/tcp
sudo ufw allow 8888/tcp

# Enable Firewall
echo "y" | sudo ufw enable

echo "===================================================="
echo " aaPanel successfully installed!"
echo " Please copy the login credentials displayed above."
echo "===================================================="