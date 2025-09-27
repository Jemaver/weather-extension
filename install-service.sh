#!/bin/bash

# Скрипт для встановлення Weather Extension як systemd сервісу

set -e

# Кольори для виводу
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Функція для виводу повідомлень
print_message() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Перевіряємо, чи запущено як root
if [[ $EUID -eq 0 ]]; then
   print_error "Цей скрипт не повинен запускатися як root!"
   print_message "Запустіть його звичайним користувачем: ./install-service.sh"
   exit 1
fi

# Отримуємо поточного користувача
USER=$(whoami)
USER_ID=$(id -u)

print_message "Встановлення Weather Extension для користувача: $USER"

# Створюємо директорії
print_message "Створення директорій..."
mkdir -p ~/.config/systemd/user
mkdir -p ~/.config/weather-extension

# Копіюємо service файл
print_message "Копіювання systemd service файлу..."
cp weather-extension.service ~/.config/systemd/user/

# Оновлюємо шляхи в service файлі
print_message "Оновлення шляхів в service файлі..."
sed -i "s|/home/andrii/Documents/Projects/weather-extension|$(pwd)|g" ~/.config/systemd/user/weather-extension.service

# Перезавантажуємо systemd
print_message "Перезавантаження systemd..."
systemctl --user daemon-reload

# Включаємо сервіс
print_message "Включення сервісу..."
systemctl --user enable weather-extension.service

# Запускаємо сервіс
print_message "Запуск сервісу..."
systemctl --user start weather-extension.service

# Перевіряємо статус
print_message "Перевірка статусу сервісу..."
if systemctl --user is-active --quiet weather-extension.service; then
    print_message "✅ Weather Extension успішно встановлено та запущено!"
    print_message "Сервіс буде автоматично запускатися при вході в систему"
else
    print_error "❌ Помилка запуску сервісу"
    print_message "Перевірте логи: journalctl --user -u weather-extension.service"
    exit 1
fi

print_message ""
print_message "Корисні команди:"
print_message "  Перевірити статус: systemctl --user status weather-extension.service"
print_message "  Перезапустити:     systemctl --user restart weather-extension.service"
print_message "  Зупинити:          systemctl --user stop weather-extension.service"
print_message "  Переглянути логи:  journalctl --user -u weather-extension.service -f"
print_message "  Видалити сервіс:   systemctl --user disable weather-extension.service"
