# Developer Guide - Weather Extension

## 🚀 Publishing Options

### 1. GitHub Repository

#### Quick Setup
```bash
# Prepare for GitHub
./prepare-github.sh

# Create repository on GitHub
# Connect and push
git remote add origin https://github.com/YOUR_USERNAME/weather-extension.git
git branch -M main
git push -u origin main
```

#### Repository Structure
```
weather-extension/
├── weather_app.py              # Main application
├── config.json                 # Default configuration
├── install.sh                  # Installation script
├── install-service.sh          # Systemd service installer
├── uninstall-service.sh        # Service uninstaller
├── test-run.sh                 # Test runner
├── create-gnome-extension.sh   # GNOME Extension creator
├── prepare-github.sh           # GitHub preparation
├── weather-extension.desktop   # Desktop file
├── weather-extension.service   # Systemd service
├── gnome-extension/            # GNOME Extension files
│   ├── metadata.json
│   └── extension.js
├── README.md                   # Main documentation
├── FEATURES.md                 # Feature list
├── INTERNATIONALIZATION.md     # i18n documentation
├── LANGUAGE_UPDATE.md          # Language update info
├── CHANGELOG.md                # Version history
├── DEVELOPER.md                # This file
├── LICENSE                     # MIT License
└── .gitignore                  # Git ignore rules
```

### 2. GNOME Extensions Website

#### Create Extension Package
```bash
# Create GNOME Extension ZIP
./create-gnome-extension.sh

# Upload weather-extension.zip to:
# https://extensions.gnome.org/
```

#### Extension Requirements
- **UUID**: `weather-extension@weather-extension.github.io`
- **GNOME Shell**: 3.36+
- **Dependencies**: Python 3.6+, GTK3, AppIndicator3
- **API**: OpenWeatherMap

### 3. Ubuntu PPA (Personal Package Archive)

#### Package Structure
```
weather-extension/
├── debian/
│   ├── control
│   ├── changelog
│   ├── copyright
│   ├── rules
│   └── weather-extension.install
├── weather_app.py
├── weather-extension.desktop
└── weather-extension.service
```

#### Control File
```
Source: weather-extension
Section: utils
Priority: optional
Maintainer: Your Name <your.email@example.com>
Build-Depends: debhelper (>= 9), python3-all, python3-setuptools
Standards-Version: 4.1.1
Homepage: https://github.com/yourusername/weather-extension

Package: weather-extension
Architecture: all
Depends: ${python3:Depends}, python3-gi, python3-requests, gir1.2-appindicator3-0.1, gir1.2-gtk-3.0
Description: Weather Extension for Ubuntu
 A beautiful weather indicator for the Ubuntu status bar with multi-language
 support, automatic updates, and easy configuration.
 .
 Features:
  - Current weather display in status bar
  - Automatic updates every 5 minutes
  - Easy city change through GUI
  - API key configuration through interface
  - Multi-language support (English/Ukrainian)
  - Systemd service support
  - Comprehensive logging
```

### 4. Snap Package

#### Snapcraft Configuration
```yaml
name: weather-extension
version: '2.0.0'
summary: Weather Extension for Ubuntu
description: |
  A beautiful weather indicator for the Ubuntu status bar with multi-language
  support, automatic updates, and easy configuration.

grade: stable
confinement: strict

parts:
  weather-extension:
    plugin: python
    source: .
    python-version: python3
    requirements:
      - requirements.txt
    stage-packages:
      - gir1.2-appindicator3-0.1
      - gir1.2-gtk-3.0

apps:
  weather-extension:
    command: weather_app.py
    plugs:
      - home
      - network
      - desktop
      - desktop-legacy
```

### 5. Flatpak Package

#### Manifest File
```json
{
  "app-id": "io.github.weather-extension",
  "runtime": "org.gnome.Platform",
  "runtime-version": "43",
  "sdk": "org.gnome.Sdk",
  "command": "weather-extension",
  "finish-args": [
    "--share=ipc",
    "--socket=wayland",
    "--socket=x11",
    "--device=dri",
    "--talk-name=org.freedesktop.Notifications"
  ],
  "modules": [
    {
      "name": "weather-extension",
      "buildsystem": "simple",
      "build-commands": [
        "install -D weather_app.py /app/bin/weather-extension",
        "install -D weather-extension.desktop /app/share/applications/io.github.weather-extension.desktop"
      ],
      "sources": [
        {
          "type": "file",
          "path": "weather_app.py"
        },
        {
          "type": "file",
          "path": "weather-extension.desktop"
        }
      ]
    }
  ]
}
```

## 📦 Distribution Methods

### 1. Direct Download
- **GitHub Releases**: ZIP files with installation scripts
- **Website**: Direct download from project website
- **Mirrors**: Mirror on multiple file hosting services

### 2. Package Managers
- **APT**: Ubuntu/Debian packages
- **Snap**: Universal Linux packages
- **Flatpak**: Cross-distribution packages
- **Homebrew**: macOS packages (if ported)

### 3. App Stores
- **GNOME Software**: Through GNOME Extensions
- **Ubuntu Software**: Through Snap Store
- **Flathub**: Through Flatpak repository

## 🔧 Development Setup

### Prerequisites
```bash
# Install dependencies
sudo apt install python3-gi python3-requests gir1.2-appindicator3-0.1 gir1.2-gtk-3.0

# Install development tools
sudo apt install git build-essential devscripts debhelper
```

### Development Workflow
```bash
# Clone repository
git clone https://github.com/yourusername/weather-extension.git
cd weather-extension

# Install locally
./install.sh

# Test
./test-run.sh

# Create packages
./create-gnome-extension.sh
./prepare-github.sh
```

### Testing
```bash
# Run tests
python3 -m pytest tests/

# Test installation
./install.sh
./install-service.sh

# Test uninstallation
./uninstall-service.sh
```

## 📋 Release Checklist

### Before Release
- [ ] Update version numbers
- [ ] Update CHANGELOG.md
- [ ] Test all features
- [ ] Update documentation
- [ ] Create release notes

### Release Process
1. **Create Git Tag**
   ```bash
   git tag -a v2.0.0 -m "Release version 2.0.0"
   git push origin v2.0.0
   ```

2. **Create GitHub Release**
   - Go to GitHub → Releases → Create new release
   - Tag: v2.0.0
   - Title: Weather Extension v2.0.0
   - Upload packages

3. **Update GNOME Extensions**
   - Upload new version to extensions.gnome.org
   - Update metadata.json version

4. **Update Package Repositories**
   - Update PPA packages
   - Update Snap packages
   - Update Flatpak packages

## 🌐 Internationalization

### Adding New Languages
1. **Add to Localization class**
2. **Create translation files**
3. **Update language detection**
4. **Test translations**

### Translation Files
```
po/
├── en.po
├── uk.po
├── de.po
└── fr.po
```

## 🐛 Bug Reports

### Issue Template
```markdown
**Bug Description**
Brief description of the bug

**Steps to Reproduce**
1. Step one
2. Step two
3. Step three

**Expected Behavior**
What should happen

**Actual Behavior**
What actually happens

**System Information**
- OS: Ubuntu 22.04
- GNOME Version: 42
- Weather Extension Version: 2.0.0

**Logs**
Attach relevant log files
```

## 🤝 Contributing

### Pull Request Process
1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

### Code Style
- Follow PEP 8 for Python
- Use meaningful variable names
- Add comments for complex logic
- Write tests for new features

## 📞 Support

### Documentation
- README.md - Main documentation
- FEATURES.md - Feature list
- INTERNATIONALIZATION.md - i18n guide
- DEVELOPER.md - This file

### Community
- GitHub Issues - Bug reports and feature requests
- GitHub Discussions - General discussion
- Email - Direct support

## 🎯 Future Plans

### Short Term
- More languages (German, French, Spanish)
- Better error handling
- Performance optimizations

### Long Term
- Weather forecasts
- Multiple locations
- Custom themes
- Plugin system

Weather Extension is ready for distribution! 🚀
