import os
import requests

# Load credentials from environment variables
CF_API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")
ZONE_ID = os.getenv("CLOUDFLARE_ZONE_ID")
DOMAIN = "yourdomain.com"  # Replace with your domain
SERVER_IP = "23.254.202.81"  # Replace with your VPS IP

HEADERS = {
    "Authorization": f"Bearer {CF_API_TOKEN}",
    "Content-Type": "application/json"
}

def create_dns_record():
    """Creates a proxied (Orange Cloud) A Record pointing to the VPS IP"""
    url = f"https://api.cloudflare.com/client/v4/zones/{ZONE_ID}/dns_records"
    data = {
        "type": "A",
        "name": DOMAIN,
        "content": SERVER_IP,
        "ttl": 1,  # Automatic
        "proxied": True  # Enables Cloudflare Protection (WAF/CDN)
    }
    response = requests.post(url, json=data, headers=HEADERS)
    if response.status_code == 200:
        print(f"[✓] DNS Record created and PROXIED for {DOMAIN}")
    else:
        print(f"[X] Failed to create DNS Record: {response.text}")

def configure_ssl_settings():
    """Sets SSL encryption mode to 'Full' to secure traffic between CF and aaPanel"""
    url = f"https://api.cloudflare.com/client/v4/zones/{ZONE_ID}/settings/ssl"
    data = {"value": "full"}
    response = requests.patch(url, json=data, headers=HEADERS)
    if response.status_code == 200:
        print("[✓] SSL settings configured to: FULL")

def security_level_high():
    """Enables high security level / WAF features on Cloudflare"""
    url = f"https://api.cloudflare.com/client/v4/zones/{ZONE_ID}/settings/security_level"
    data = {"value": "high"}
    response = requests.patch(url, json=data, headers=HEADERS)
    if response.status_code == 200:
        print("[✓] Web Application Firewall (WAF) security level set to HIGH")

def create_security_page_rule():
    """Creates a Page Rule to enforce HTTPS and extreme security on admin pages"""
    url = f"https://api.cloudflare.com/client/v4/zones/{ZONE_ID}/pagerules"
    data = {
        "targets": [
            {
                "target": "url",
                "constraint": {"operator": "matches", "value": f"*{DOMAIN}/*"}
            }
        ],
        "actions": [
            {"id": "always_use_https"},
            {"id": "security_level", "value": "under_attack"}  # Optional challenge mode
        ],
        "priority": 1,
        "status": "active"
    }
    response = requests.post(url, json=data, headers=HEADERS)
    if response.status_code == 200:
        print("[✓] Cloudflare Page Rules applied successfully")

if __name__ == "__main__":
    if not CF_API_TOKEN or not ZONE_ID:
        print("[!] Error: Please set CLOUDFLARE_API_TOKEN and CLOUDFLARE_ZONE_ID env vars.")
    else:
        print("[*] Launching Cloudflare Automation...")
        create_dns_record()
        configure_ssl_settings()
        security_level_high()
        create_security_page_rule()