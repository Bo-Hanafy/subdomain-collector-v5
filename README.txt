       .-"      "-.
      /            \
     |,  .-.  .-.  ,|
     | )(_o/  \o_)( |
     |/     /\     \|
     (_     ^^     _)
      \__|IIIIII|__/
       | \IIIIII/ |
       \          /
        `--------`

     [ Subdomain Collector ]
       Made by SilentPayload


# Subdomain Collector

This toolkit automates subdomain enumeration using multiple tools:
- Subfinder
- Assetfinder
- Sublist3r
- Findomain
- SubdomainFinder (c99.nl scraping)
- ShrewdEye API (txt download)
- Anew (for deduplication)

## Output
- `all_subdomains.txt` → all gathered subdomains.
- `unique_subdomains.txt` → deduplicated list using anew.

## Usage
1. Install requirements (tools will be auto-installed if missing).
2. Run:
   ```bash
   python3 subenum.py -d target.com
