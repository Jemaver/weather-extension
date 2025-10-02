# New Features - Weather Extension

## 🎯 Configure from the status bar

You can now configure the API key and other settings directly from the status bar context menu.

### 📋 New menu

#### 🔄 Refresh
- Manually refresh the weather
- Updates data instantly

#### ⚙️ Settings
- **🏙️ Change City** - change the city used for weather
- **🔑 Configure API Key** - enter and test your API key
- **📋 View Configuration** - view current app configuration

#### ❌ Quit
- Exit the application

### 🔑 API key setup

#### What’s new
1. **Convenient dialog** - polished interface for entering the API key
2. **Instructions** - step-by-step guide to obtain a key
3. **Key testing** - "🧪 Test Key" button to verify
4. **Validation** - verify key before saving
5. **Security** - API key is hidden in configuration

#### How to use
1. Click the weather icon in the status bar
2. Choose "⚙️ Settings" → "🔑 Configure API Key"
3. Go to [openweathermap.org/api](https://openweathermap.org/api)
4. Sign up and get a free API key
5. Paste the key into the input field
6. Click "🧪 Test Key" to validate
7. Click "OK" to save

### 📊 View configuration

#### What it shows
- 🏙️ **City** - current city
- 🔑 **API Key** - key status (hidden)
- 🌡️ **Units** - metric/imperial
- ⏱️ **Update Interval** - refresh frequency
- 📁 **Config Path** - file location

### 🚨 Improved error handling

#### Error types
- **401** - API key invalid or inactive
- **404** - City not found
- **429** - Rate limit exceeded
- **No key** - API key not configured

#### Status bar indicators
- **"API?"** - API key not configured
- **"N/A"** - no connection
- **"Error"** - error fetching data

### 🎨 Improved interface

#### Menu emoji
- 🔄 Refresh
- ⚙️ Settings
- 🏙️ Change City
- 🔑 Configure API Key
- 📋 View Configuration
- ❌ Quit

#### Informative messages
- Detailed dialogs with instructions
- Success confirmations
- Clear error messages

### 🔧 Technical improvements

#### Logging
- Detailed logging of all actions
- Log levels (INFO, WARNING, ERROR)
- Logs stored at `~/.config/weather-extension/weather-extension.log`

#### Validation
- Verify API key before saving
- Validate user input
- Roll back to previous key on failure

#### Security
- API key not displayed in configuration
- Safe preferences storage
- Check for key presence before requests

## 🚀 How to use

1. **Start the app** (if not already running)
2. **Find the icon** in the status bar (may show "API?")
3. **Right-click** the icon
4. **Choose "⚙️ Settings"** → **"🔑 Configure API Key"**
5. **Enter your API key** and test it
6. **Click "OK"** to save
7. **Enjoy** your current weather! 🌤️

## 📝 Notes

- The API key is stored in `~/.config/weather-extension/config.json`
- The app auto-restarts when settings change
- All actions are logged for diagnostics
- The app runs in the background and does not close when the terminal closes
