#!/usr/bin/env bash
set -e

echo "=== 1. Installing Python AI-QE dependencies ==="
pip install --upgrade pip
pip install -r requirements.txt

echo "=== 2. Installing Node.js tools (Playwright TS & Bruno CLI) ==="
npm install -g @playwright/test @usebruno/cli

echo "=== 3. Installing Chromium browser & OS dependencies ==="
playwright install --with-deps chromium

echo "=== 4. Preparing .env file if missing ==="
if [ ! -f .env ] && [ -f .env.example ]; then
  cp .env.example .env
fi

echo "=== Alchemy AI-QE Lab Environment Ready! ==="
