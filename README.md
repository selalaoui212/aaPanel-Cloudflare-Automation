# Automated aaPanel & Cloudflare Infrastructure Provisioning

An automated Devops/Hosting blueprint to deploy, secure, and configure an **aaPanel** control panel on a **Ubuntu VPS**, fully integrated with **Cloudflare's Web Application Firewall (WAF)**, custom Page Rules, and Full SSL encryption.

## Features
- **Automated Server Hardening:** Shell script installs aaPanel silently and configures the system firewall (`ufw`) to restrict malicious access.
- **Cloudflare DNS Automation:** Python script creates proxied `A` records dynamically via Cloudflare API v4.
- **WAF & Security Hardening:** Automated enforcement of Cloudflare Security Level to 'High' and deployment of custom Page Rules.
- **End-to-End SSL:** Enforces automatic global HTTPS redirection and Full SSL handshake proxying.

## How to Run

1. **Deploy the Server Control Panel:**
   Connect to your clean Ubuntu VPS and execute the shell script:
   ```bash
   chmod +x install_aapanel.sh
   ./install_aapanel.sh