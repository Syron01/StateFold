#!/usr/bin/env bash
# GenText On-Device Android Benchmark Script (llama.cpp / mobile runtime)
# Run once an Android phone is connected via ADB (`adb devices`).
set -euo pipefail

MODEL_PATH="${1:-/data/local/tmp/gentext-v1.gguf}"
LLAMA_CLI="${2:-/data/local/tmp/llama-cli}"
THREADS="${3:-6}"

if ! command -v adb >/dev/null 2>&1; then
  echo "ERROR: adb not found in PATH."
  exit 1
fi

adb wait-for-device
echo "=== Device Info ==="
adb shell getprop ro.product.model
adb shell getprop ro.hardware
adb shell cat /proc/meminfo | head -n 3

echo "=== Thermal Before ==="
adb shell dumpsys battery | grep -E "temperature|level" || true

echo "=== Running Benchmark (60+ TPS target) ==="
adb shell "${LLAMA_CLI} -m ${MODEL_PATH} -t ${THREADS} -n 128 -c 2048 -p 'Sen yağmurlu bir İstanbul gecesinde Kadıköy iskelesinde bekleyen eski bir dedektifsin. Kısa bir giriş yap.' --no-display-prompt"

echo "=== Thermal After ==="
adb shell dumpsys battery | grep -E "temperature|level" || true
