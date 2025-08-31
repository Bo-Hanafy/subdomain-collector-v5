#!/usr/bin/env python3
import os
import argparse
import subprocess
import requests
import re

BANNER = r"""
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
"""

def run_tool(cmd, outfile):
    try:
        with open(outfile, "w") as f:
            subprocess.run(cmd, stdout=f, stderr=subprocess.DEVNULL, check=False, text=True)
    except FileNotFoundError:
        print(f"[!] Tool not found: {' '.join(cmd)}")

def fetch_c99nl(domain, outfile):
    try:
        url = f"https://subdomainfinder.c99.nl/scans/{domain}/"
        r = requests.get(url, timeout=15)
        subs = set(re.findall(r">(\S*?\." + re.escape(domain) + r")<", r.text))
        with open(outfile, "w") as f:
            for s in sorted(subs):
                f.write(s + "\n")
        print(f"[+] c99nl found {len(subs)} subdomains")
    except Exception as e:
        print(f"[!] c99nl fetch failed: {e}")

def fetch_shrewdeye(domain, outfile):
    try:
        url = f"https://shrewdeye.app/domains/{domain}.txt"
        r = requests.get(url, timeout=15)
        subs = set(r.text.splitlines())
        with open(outfile, "w") as f:
            for s in sorted(subs):
                f.write(s + "\n")
        print(f"[+] ShrewdEye found {len(subs)} subdomains")
    except Exception as e:
        print(f"[!] ShrewdEye fetch failed: {e}")

def main():
    print(BANNER)
    parser = argparse.ArgumentParser(description="Subdomain Collector")
    parser.add_argument("-d", "--domain", required=True, help="Target domain")
    args = parser.parse_args()
    domain = args.domain

    outdir = os.path.join("results", domain)
    rawdir = os.path.join(outdir, "raw")
    os.makedirs(rawdir, exist_ok=True)

    # Run tools
    run_tool(["subfinder", "-silent", "-d", domain], os.path.join(rawdir, "subfinder.txt"))
    run_tool(["assetfinder", "--subs-only", domain], os.path.join(rawdir, "assetfinder.txt"))
    run_tool(["sublist3r", "-d", domain, "-o", os.path.join(rawdir, "sublist3r.txt")], os.path.join(rawdir, "sublist3r.txt"))
    run_tool(["findomain", "-t", domain, "-u", os.path.join(rawdir, "findomain.txt")], os.path.join(rawdir, "findomain.txt"))

    # Fetch from c99.nl
    fetch_c99nl(domain, os.path.join(rawdir, "c99nl.txt"))

    # Fetch from ShrewdEye
    fetch_shrewdeye(domain, os.path.join(rawdir, "shrewdeye.txt"))

    # Merge results into all_subdomains.txt
    all_file = os.path.join(outdir, "all_subdomains.txt")
    with open(all_file, "w") as outfile:
        for file in os.listdir(rawdir):
            with open(os.path.join(rawdir, file)) as f:
                for line in f:
                    outfile.write(line.strip() + "\n")

    # Deduplicate with anew
    uniq_file = os.path.join(outdir, "unique_subdomains.txt")
    try:
        with open(all_file, "r") as f:
            subprocess.run(["anew"], stdin=f, stdout=open(uniq_file, "w"), text=True)
        print(f"[+] Unique subdomains saved to {uniq_file}")
    except FileNotFoundError:
        print("[!] anew not found, please install it using subenum.sh")

if __name__ == "__main__":
    main()
