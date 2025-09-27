#!/bin/bash

# Скрипт для створення GNOME Extension пакету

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
    echo -e "${BLUE}  GNOME Extension Package Creator${NC}"
    echo -e "${BLUE}================================${NC}"
}

print_header

# Створюємо тимчасову директорію
TEMP_DIR=$(mktemp -d)
EXTENSION_DIR="$TEMP_DIR/weather-extension@weather-extension.github.io"

print_message "Creating GNOME Extension package..."

# Створюємо структуру директорій
mkdir -p "$EXTENSION_DIR"

# Копіюємо файли
print_message "Copying extension files..."
cp gnome-extension/metadata.json "$EXTENSION_DIR/"
cp gnome-extension/extension.js "$EXTENSION_DIR/"

# Копіюємо Python скрипт
cp weather_app.py "$EXTENSION_DIR/"

# Створюємо схему налаштувань
print_message "Creating settings schema..."
mkdir -p "$EXTENSION_DIR/schemas"
cat > "$EXTENSION_DIR/schemas/org.gnome.shell.extensions.weather-extension.gschema.xml" << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<schemalist>
  <schema id="org.gnome.shell.extensions.weather-extension" path="/org/gnome/shell/extensions/weather-extension/">
    <key name="api-key" type="s">
      <default>""</default>
      <summary>OpenWeatherMap API Key</summary>
      <description>API key for OpenWeatherMap weather service</description>
    </key>
    <key name="city" type="s">
      <default>"Kyiv"</default>
      <summary>City</summary>
      <description>City for weather information</description>
    </key>
    <key name="units" type="s">
      <default>"metric"</default>
      <summary>Units</summary>
      <description>Temperature units (metric or imperial)</description>
    </key>
    <key name="update-interval" type="i">
      <default>300</default>
      <summary>Update Interval</summary>
      <description>Weather update interval in seconds</description>
    </key>
    <key name="language" type="s">
      <default>"en"</default>
      <summary>Language</summary>
      <description>Interface language (en or uk)</description>
    </key>
  </schema>
</schemalist>
EOF

# Створюємо README для розширення
print_message "Creating extension README..."
cat > "$EXTENSION_DIR/README.md" << 'EOF'
# Weather Extension for GNOME Shell

A beautiful weather indicator for the GNOME Shell status bar with multi-language support.

## Features

- 🌤️ Current weather in status bar
- 🔄 Automatic updates every 5 minutes
- 🏙️ Easy city change
- 🔑 API key configuration
- 🌐 Multi-language support (English/Ukrainian)
- ⚙️ Easy configuration through GUI

## Installation

1. Download the extension ZIP file
2. Extract to `~/.local/share/gnome-shell/extensions/`
3. Enable in GNOME Extensions app
4. Configure your API key

## Configuration

1. Get API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Right-click weather icon → Settings → Configure API Key
3. Enter your API key and test it

## Requirements

- GNOME Shell 3.36+
- Python 3.6+
- OpenWeatherMap API key

## License

MIT License
EOF

# Створюємо ZIP файл
print_message "Creating ZIP package..."
cd "$TEMP_DIR"
zip -r weather-extension.zip weather-extension@weather-extension.github.io/

# Копіюємо в поточну директорію
cp weather-extension.zip "$(dirname "$0")/" 2>/dev/null || true

print_message "✅ GNOME Extension package created: weather-extension.zip"
print_message "Package location: $(pwd)/weather-extension.zip"

# Очищаємо тимчасові файли
rm -rf "$TEMP_DIR"

print_message ""
print_message "Next steps:"
print_message "1. Upload weather-extension.zip to GNOME Extensions website"
print_message "2. Or install locally: gnome-extensions install weather-extension.zip"
print_message "3. Enable in GNOME Extensions app"
