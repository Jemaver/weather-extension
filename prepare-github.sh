#!/bin/bash

# Скрипт для підготовки проекту до завантаження на GitHub

set -e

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
    echo -e "${BLUE}  GitHub Repository Preparation${NC}"
    echo -e "${BLUE}================================${NC}"
}

print_header

# Перевіряємо, чи є git репозиторій
if [ ! -d ".git" ]; then
    print_message "Initializing Git repository..."
    git init
fi

# Додаємо всі файли
print_message "Adding files to Git..."
git add .

# Створюємо коміт
print_message "Creating initial commit..."
git commit -m "Initial commit: Weather Extension with multi-language support

Features:
- 🌤️ Weather display in status bar
- 🔄 Automatic updates every 5 minutes
- 🏙️ Easy city change
- 🔑 API key configuration through GUI
- 🌐 Multi-language support (English/Ukrainian)
- 🚀 Systemd service support
- 📝 Comprehensive logging
- ⚙️ Easy installation scripts

Technical:
- Python 3.6+ with GTK3
- AppIndicator3 for status bar
- OpenWeatherMap API integration
- Systemd user service
- Multi-language localization system"

print_message "✅ Git repository prepared!"

print_message ""
print_message "Next steps to upload to GitHub:"
print_message "1. Create a new repository on GitHub:"
print_message "   - Go to https://github.com/new"
print_message "   - Repository name: weather-extension"
print_message "   - Description: Weather Extension for Ubuntu with multi-language support"
print_message "   - Make it public"
print_message "   - Don't initialize with README (we already have one)"
print_message ""
print_message "2. Connect local repository to GitHub:"
print_message "   git remote add origin https://github.com/YOUR_USERNAME/weather-extension.git"
print_message "   git branch -M main"
print_message "   git push -u origin main"
print_message ""
print_message "3. Create releases:"
print_message "   - Go to GitHub repository → Releases → Create a new release"
print_message "   - Tag version: v2.0.0"
print_message "   - Title: Weather Extension v2.0.0"
print_message "   - Description: Multi-language weather extension with GUI configuration"
print_message "   - Upload weather-extension.zip as release asset"
print_message ""
print_message "4. Create GNOME Extension package:"
print_message "   ./create-gnome-extension.sh"
print_message "   Upload weather-extension.zip to https://extensions.gnome.org/"
