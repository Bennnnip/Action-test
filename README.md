# 🎨 Terminal Theme Plugin - Multi-Theme Edition

A beautiful terminal theme plugin that provides colorful syntax highlighting for command structures with multiple theme options. Transform your terminal experience with intelligent command highlighting that shows the structure of each command with distinct colors for options, paths, and arguments.

**Available Themes:**
- 🌸 **Pastel** - Soft, easy-on-the-eyes pastel colors (default)
- 👑 **M365Princess** - Bright, vibrant M365Princess-inspired colors

## ✨ Features

- **🎭 Multiple Themes**: Choose between Pastel and M365Princess styles
- **🌈 Beautiful Color Schemes**: 
  - Pastel: Soft colors easy on the eyes
  - M365Princess: Bright, vibrant colors for maximum impact
- **🔍 Command Structure Highlighting**: Intelligently highlights different parts of commands:
  - Commands in theme-appropriate bright colors
  - Options with colorful background blocks
  - Paths with distinct highlighting
  - Arguments in complementary shades
- **📚 Command-Specific Highlighting**: Special highlighting for popular commands:
  - `ls`, `cd`, `cp`, `mv`
  - `grep`, `find`, `git`
  - Generic highlighting for any other command
- **📖 Structure Guides**: Visual guides showing command syntax structure
- **🐚 Shell Integration**: Works with bash and zsh
- **🔄 Theme Switching**: Easy runtime theme switching
- **🎯 Easy Installation**: One-command installation script

## 🎥 Preview

The plugin transforms commands like this:

```bash
# Before (plain text)
ls -la /home/user

# After (with beautiful colors and backgrounds)
ls -la /home/user
#  └─┬─┘ └──┬──┘
#    │     └── Path (pastel yellow background)
#    └── Options (pastel green background)
```

## 🚀 Quick Installation

1. **Clone or download the plugin files**
2. **Run the installer**:
   ```bash
   chmod +x install-theme.sh
   ./install-theme.sh
   ```
3. **Restart your terminal** or run:
   ```bash
   source ~/.bashrc  # for bash
   # or
   source ~/.zshrc   # for zsh
   ```

## 📋 Usage

### Basic Commands

```bash
# Show welcome and help
theme

# Highlight any command (uses current theme)
highlight_cmd "ls -la /home/user"
hl "git commit -m 'Add feature'"  # Short alias

# Theme switching
theme_switch pastel              # Switch to pastel theme
theme_switch m365princess        # Switch to M365Princess theme
switch_theme pastel              # Short alias

# Show command structure guide
cmd_guide ls
guide git  # Short alias

# Show demonstration of all features
theme demo
theme_demo                       # Alternative

# Direct theme usage (without installation)
python3 terminal-theme-plugin.py --theme=pastel highlight "command"
python3 terminal-theme-plugin.py --theme=m365princess demo
python3 terminal-theme-plugin.py themes  # List available themes
```

### Command Examples

The plugin provides beautiful highlighting for these command patterns:

#### File Operations
```bash
ls -la /home/user           # List files with options and path
cd ~/Documents              # Change directory
cp -r source/ destination/  # Copy with options, source, and destination
mv file.txt backup/         # Move file to destination
```

#### Search and Find
```bash
grep -n "pattern" file.txt     # Search with options, pattern, and files
find /home -name "*.py"        # Find with path and search criteria
```

#### Version Control
```bash
git commit -m "Add feature"    # Git with subcommand, options, and arguments
git push origin main           # Git operations with multiple arguments
```

#### Generic Commands
```bash
docker run -it ubuntu:latest   # Any command gets intelligent highlighting
npm install --save package     # Options and arguments are color-coded
```

## 🎨 Color Schemes

### Pastel Theme (Default)
Carefully selected soft colors easy on the eyes:
- **Commands**: Bright blue, pink, green, yellow, purple
- **Options**: Pastel green with soft background blocks
- **Paths**: Pastel yellow with soft background blocks  
- **Arguments**: Pastel cyan, orange, lavender
- **Backgrounds**: Soft pastel blocks for better visibility

### M365Princess Theme
Bright, vibrant colors inspired by the popular M365Princess oh-my-posh theme:
- **Commands**: Hot pink with white text
- **Options**: Bright purple with white text
- **Paths**: Bright yellow with dark text
- **Arguments**: Bright teal with white text
- **Style**: High-contrast blocks for maximum visual impact

## 📁 Project Structure

```
.
├── terminal-theme-plugin.py   # Main plugin implementation
├── install-theme.sh          # Installation script
└── README.md                 # This documentation
```

After installation:
```
~/.terminal-theme-plugin/
├── terminal-theme-plugin.py  # Main plugin
├── theme                     # Wrapper script
├── bash-integration.sh       # Bash shell integration
└── zsh-integration.sh        # Zsh shell integration
```

## 🔧 Advanced Configuration

### Custom Colors

You can modify the colors by editing the `PastelColors` class in `terminal-theme-plugin.py`:

```python
class PastelColors:
    PASTEL_PINK = '\033[38;5;217m'     # Modify these values
    PASTEL_BLUE = '\033[38;5;153m'     # to customize colors
    # ... more colors
```

### Adding New Commands

To add highlighting for new commands, extend the `_init_command_patterns()` method:

```python
'your_command': {
    'command': self.colors.BRIGHT_BLUE,
    'options': self.colors.PASTEL_GREEN,
    'args': self.colors.PASTEL_YELLOW,
    'pattern': r'^(your_command)\s*(.*)$'
}
```

### Shell Prompt Customization

The plugin installs a beautiful pastel prompt. To customize it, edit the shell integration files:

- Bash: `~/.terminal-theme-plugin/bash-integration.sh`
- Zsh: `~/.terminal-theme-plugin/zsh-integration.sh`

## 🆘 Troubleshooting

### Colors Not Showing
1. **Check terminal support**: Ensure your terminal supports 256 colors
2. **Test color support**: Run `echo $TERM` (should show something like `xterm-256color`)
3. **Force color mode**: Add `export TERM=xterm-256color` to your shell config

### Plugin Not Loading
1. **Check installation**: Verify files exist in `~/.terminal-theme-plugin/`
2. **Check shell config**: Look for the plugin source line in `~/.bashrc` or `~/.zshrc`
3. **Reload shell**: Run `source ~/.bashrc` or restart terminal

### Python Issues
1. **Check Python**: Ensure Python 3 is installed: `python3 --version`
2. **Check permissions**: Ensure plugin files are executable: `chmod +x ~/.terminal-theme-plugin/*`

## 🤝 Contributing

Contributions are welcome! Here are some ideas:

- **Add support for more commands** (docker, kubectl, terraform, etc.)
- **Create themes** (dark mode, high contrast, etc.)
- **Add more shell support** (fish, PowerShell, etc.)
- **Improve highlighting logic** for complex command patterns
- **Add configuration files** for user customization

## 📜 License

This project is open source. Feel free to use, modify, and distribute!

## 🙏 Acknowledgments

- Inspired by modern terminal themes and syntax highlighting
- Built with love for the command-line community
- Thanks to all terminal enthusiasts who appreciate beautiful interfaces

---

**Enjoy your beautiful, colorful terminal! 🌈✨**

*Created by Ben Promkaew* 