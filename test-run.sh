#!/bin/bash

# Скрипт для тестування Weather Extension

# Кольори для виводу
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_message() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE}  Weather Extension Test Run   ${NC}"
    echo -e "${BLUE}================================${NC}"
}

print_header

print_message "Тестування Weather Extension..."

# Перевіряємо наявність Python
if ! command -v python3 &> /dev/null; then
    print_error "Python3 не знайдено!"
    exit 1
fi

# Перевіряємо наявність необхідних модулів
print_message "Перевірка залежностей..."
python3 -c "
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('AppIndicator3', '0.1')
from gi.repository import Gtk, AppIndicator3, GObject
import requests
import json
import threading
import time
import os
import sys
import signal
import logging
print('✅ Всі залежності встановлені')
" 2>/dev/null

if [ $? -ne 0 ]; then
    print_error "❌ Відсутні залежності!"
    print_message "Встановіть їх командою:"
    echo "sudo apt install python3-gi python3-requests gir1.2-appindicator3-0.1 gir1.2-gtk-3.0"
    exit 1
fi

# Перевіряємо конфігурацію
print_message "Перевірка конфігурації..."
if [ ! -f "config.json" ]; then
    print_warning "Файл config.json не знайдено, створюємо за замовчуванням..."
    cat > config.json << EOF
{
  "api_key": "c3d36568f1d310ecbb6ca1d657f2be1a",
  "city": "Kyiv",
  "units": "metric",
  "update_interval": 300
}
EOF
fi

# Тестуємо запуск
print_message "Запуск програми (натисніть Ctrl+C для зупинки)..."
print_warning "Програма буде працювати в фоновому режимі"
print_message "Перевірте статус-бар на наявність іконки погоди"

# Запускаємо програму
python3 weather_app.py
