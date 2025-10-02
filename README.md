# Weather Extension

Displays current weather in the Ubuntu status bar with optional autostart.

## Features

- 🌤️ Shows temperature and weather description in the status bar
- 🔄 Automatic updates every 5 minutes
- 🏙️ Change city via context menu
- 🔑 Configure API key via interface
- 🌐 Multi-language support (English/Ukrainian)
- 🚀 Autostart on login
- 📝 Application logging
- ⚙️ Configuration via config file

## Installation

### Quick Install

```bash
# Clone the repository
git clone <repository-url>
cd weather-extension

# Run the install script
chmod +x install.sh
./install.sh
```

### Install as a systemd service (recommended)

```bash
# After basic installation
chmod +x install-service.sh
./install-service.sh
```

## Configuration

### API Key
1. Get an API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Click the weather icon in the status bar
3. Choose **⚙️ Settings** → **🔑 Configure API Key**
4. Enter the API key and test it

### Interface Language
1. Click the weather icon in the status bar
2. Choose **⚙️ Settings** → **🌐 Language**
3. Select a language:
   - **🇺🇸 English**
   - **🇺🇦 Українська**

### Configuration File
```json
{
  "api_key": "YOUR_API_KEY_OPENWEATHERMAP",
  "city": "Kyiv",
  "units": "metric",
  "update_interval": 300,
  "language": "en"
}
```

## Run Options

### 1. Manual run
```bash
python3 ~/.local/bin/weather_app.py
```

### 2. Autostart via desktop file
The app will automatically start on login.

### 3. systemd service (recommended)
```bash
# Install the service
./install-service.sh

# Manage the service
systemctl --user status weather-extension.service
systemctl --user restart weather-extension.service
systemctl --user stop weather-extension.service
```

## Service Management

```bash
# Check status
systemctl --user status weather-extension.service

# Restart
systemctl --user restart weather-extension.service

# Stop
systemctl --user stop weather-extension.service

# View logs
journalctl --user -u weather-extension.service -f

# Remove service
./uninstall-service.sh
```

## Logs

Logs are stored at `~/.config/weather-extension/weather-extension.log`

## Uninstallation

### Remove systemd service
```bash
./uninstall-service.sh
```

### Full removal
```bash
# Delete files
rm -rf ~/.local/bin/weather_app.py
rm -rf ~/.config/weather-extension/
rm -rf ~/.config/autostart/weather-extension.desktop

# Remove systemd service (if installed)
./uninstall-service.sh
```

## Dependencies

- `python3-gi` - Python bindings for GTK
- `python3-requests` - HTTP library
- `gir1.2-appindicator3-0.1` - AppIndicator3 for status bar
- `gir1.2-gtk-3.0` - GTK3 libraries

## Requirements

- Ubuntu 18.04+ (or other GNOME-based distros)
- Python 3.6+
- Internet connection for weather data

## Troubleshooting

### App does not start
1. Check that all dependencies are installed
2. View logs: `journalctl --user -u weather-extension.service`
3. Check configuration at `~/.config/weather-extension/config.json`

### Not showing in status bar
1. Ensure `gir1.2-appindicator3-0.1` is installed
2. Restart the app
3. Check logs for errors

### API errors
1. Verify API key correctness
2. Check the city name
3. Ensure there is an internet connection
