#!/bin/bash

set -e

REQ_FILE="requirements.txt"
TOOLS_DIR="$HOME/tools"

mkdir -p "$TOOLS_DIR"

check_and_install() {
    name=$1
    url=$2
    bin=$3

    if ! command -v "$bin" &>/dev/null; then
        echo "[*] $name not found, installing..."
        cd "$TOOLS_DIR"
        if [ ! -d "$name" ]; then
            git clone "$url" "$name"
        fi
        cd "$name"
        if [ -f "go.mod" ] || [ -f "main.go" ]; then
            go build -o /usr/local/bin/$bin .
        elif [ -f "setup.py" ]; then
            pip3 install -r requirements.txt
            python3 setup.py install
        elif [ -f "Cargo.toml" ]; then
            cargo build --release
            cp target/release/$bin /usr/local/bin/
        fi
        cd "$TOOLS_DIR"
    else
        echo "[*] $name is already installed."
    fi
}

# Install from requirements.txt
check_and_install "subfinder" "https://github.com/projectdiscovery/subfinder" "subfinder"
check_and_install "assetfinder" "https://github.com/tomnomnom/assetfinder" "assetfinder"
check_and_install "sublist3r" "https://github.com/aboul3la/Sublist3r" "sublist3r"
check_and_install "findomain" "https://github.com/Findomain/Findomain" "findomain"
check_and_install "anew" "https://github.com/tomnomnom/anew" "anew"

echo "[*] All tools are installed and ready."
echo "[*] Note: curl is required for fetching from ShrewdEye API."
