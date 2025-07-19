# 🎨 Terminal Theme Plugin - Quick Reference

## 📁 Project Files

```
terminal-theme-plugin/
├── terminal-theme-plugin.py   # Main plugin (360+ lines)
├── install-theme.sh          # Auto-installer script
├── demo.sh                   # Demonstration script
├── README.md                 # Full documentation
└── REFERENCE.md              # This reference guide
```

## 🚀 Installation Commands

```bash
# Make installer executable
chmod +x install-theme.sh

# Run installer (auto-configures bash/zsh)
./install-theme.sh

# Reload shell
source ~/.bashrc    # for bash
source ~/.zshrc     # for zsh
```

## 🎯 Core Commands

### Direct Plugin Usage
```bash
# Show welcome/help
python3 terminal-theme-plugin.py

# Highlight any command
python3 terminal-theme-plugin.py highlight "ls -la /home"

# Show command structure guide
python3 terminal-theme-plugin.py guide ls

# Run full demonstration
python3 terminal-theme-plugin.py demo
```

### After Installation (Shell Integration)
```bash
# Highlight commands (main function)
highlight_cmd "git commit -m 'message'"
hl "docker run -it ubuntu"              # short alias

# Command structure guides
cmd_guide ls
guide git                               # short alias

# Plugin interface
theme                                   # show help
theme demo                             # run demo
theme_demo                             # alternative

# Quick demo
./demo.sh                              # run showcase script
```

## 🌈 Supported Commands

### File Operations
| Command | Structure | Example |
|---------|-----------|---------|
| `ls` | `ls [options] [path]` | `ls -la /home/user` |
| `cd` | `cd [path]` | `cd ~/Documents` |
| `cp` | `cp [options] source dest` | `cp -r src/ dst/` |
| `mv` | `mv [options] source dest` | `mv file.txt backup/` |

### Search & Find
| Command | Structure | Example |
|---------|-----------|---------|
| `grep` | `grep [options] pattern [files]` | `grep -n "text" *.py` |
| `find` | `find [path] [options]` | `find /home -name "*.js"` |

### Version Control
| Command | Structure | Example |
|---------|-----------|---------|
| `git` | `git subcommand [options] [args]` | `git commit -m "Update"` |

### Generic Commands
Any other command gets intelligent highlighting:
- **Command**: Bright blue
- **Options** (starting with `-`): Green background blocks
- **Paths** (containing `/`): Yellow highlighting
- **Arguments**: Cyan highlighting

## 🎨 Color Scheme Reference

### Pastel Colors (256-color mode)
```
PASTEL_PINK     = \033[38;5;217m    # Light pink
PASTEL_BLUE     = \033[38;5;153m    # Light blue  
PASTEL_GREEN    = \033[38;5;157m    # Light green
PASTEL_YELLOW   = \033[38;5;229m    # Light yellow
PASTEL_PURPLE   = \033[38;5;183m    # Light purple
PASTEL_CYAN     = \033[38;5;159m    # Light cyan
PASTEL_ORANGE   = \033[38;5;223m    # Light orange
PASTEL_LAVENDER = \033[38;5;189m    # Light lavender
```

### Bright Colors (emphasis)
```
BRIGHT_PINK     = \033[38;5;213m    # Commands
BRIGHT_BLUE     = \033[38;5;117m    # Commands
BRIGHT_GREEN    = \033[38;5;120m    # Commands
BRIGHT_YELLOW   = \033[38;5;226m    # Commands
BRIGHT_PURPLE   = \033[38;5;177m    # Commands
```

### Background Blocks
```
BG_PASTEL_PINK   = \033[48;5;224m   # Destination files
BG_PASTEL_BLUE   = \033[48;5;195m   # Paths, subcommands
BG_PASTEL_GREEN  = \033[48;5;194m   # Options/flags
BG_PASTEL_YELLOW = \033[48;5;230m   # Source files, paths
```

## 📋 Example Outputs

### ls Command
```bash
Input:  ls -la /home/user
Output: [BRIGHT_BLUE]ls[RESET] [BG_GREEN]-la[RESET] [BG_YELLOW]/home/user[RESET]
```

### git Command  
```bash
Input:  git commit -m "Add feature"
Output: [BRIGHT_PINK]git[RESET] [BG_BLUE]commit[RESET] [BG_GREEN]-m[RESET] [YELLOW]"Add feature"[RESET]
```

### Generic Command
```bash
Input:  docker run -it ubuntu:latest
Output: [BRIGHT_BLUE]docker[RESET] [CYAN]run[RESET] [BG_GREEN]-it[RESET] [CYAN]ubuntu:latest[RESET]
```

## 🔧 Installation Locations

### Plugin Files
```
~/.terminal-theme-plugin/
├── terminal-theme-plugin.py    # Main plugin
├── theme                       # Wrapper script  
├── bash-integration.sh         # Bash functions & prompt
└── zsh-integration.sh          # Zsh functions & prompt
```

### Shell Integration
```bash
# Added to ~/.bashrc and ~/.zshrc:
if [ -f "$HOME/.terminal-theme-plugin/bash-integration.sh" ]; then
    source "$HOME/.terminal-theme-plugin/bash-integration.sh"
fi

# Added to PATH:
export PATH="$PATH:$HOME/.terminal-theme-plugin"
```

## 🎭 Prompt Styles

### Bash Prompt
```
┌─[user@hostname]─[/current/path]
└─$ 
```

### Zsh Prompt  
```
┌─[user@hostname]─[/current/path]
└─% 
```

## 🛠️ Customization Points

### Adding New Commands
Edit `_init_command_patterns()` in `terminal-theme-plugin.py`:
```python
'new_cmd': {
    'command': self.colors.BRIGHT_BLUE,
    'options': self.colors.PASTEL_GREEN,
    'args': self.colors.PASTEL_YELLOW,
    'pattern': r'^(new_cmd)\s*(.*)$'
}
```

### Modifying Colors
Edit `PastelColors` class:
```python
class PastelColors:
    PASTEL_PINK = '\033[38;5;217m'    # Change this number
    # ... other colors
```

### Custom Shell Functions
Add to `bash-integration.sh` or `zsh-integration.sh`:
```bash
my_highlight() {
    python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" highlight "$*"
}
```

## 🐛 Troubleshooting Quick Fixes

### Colors Not Showing
```bash
# Check terminal color support
echo $TERM

# Force 256-color mode
export TERM=xterm-256color

# Test colors
python3 -c "print('\033[38;5;217mPink\033[0m \033[38;5;153mBlue\033[0m')"
```

### Plugin Not Found
```bash
# Check installation
ls -la ~/.terminal-theme-plugin/

# Check PATH
echo $PATH | grep terminal-theme-plugin

# Manual source
source ~/.terminal-theme-plugin/bash-integration.sh
```

### Python Issues
```bash
# Check Python version
python3 --version

# Test plugin directly
python3 ~/.terminal-theme-plugin/terminal-theme-plugin.py demo
```

## 🎪 Demo Commands

```bash
# Quick showcase
./demo.sh

# Individual tests
highlight_cmd "ls -la /home"
highlight_cmd "git push origin main"
highlight_cmd "cp -r src/ backup/"
highlight_cmd "grep -rn 'TODO' ."

# Structure guides
cmd_guide ls
cmd_guide git
cmd_guide cp

# Full demonstration
theme demo
```

## 📊 Feature Matrix

| Feature | Status | Command | Description |
|---------|--------|---------|-------------|
| ✅ Command highlighting | Ready | `highlight_cmd` | Colors for all command parts |
| ✅ Background blocks | Ready | Auto | Soft colored backgrounds |
| ✅ Structure guides | Ready | `cmd_guide` | Visual command syntax |
| ✅ Shell integration | Ready | Auto | Bash/Zsh functions & prompt |
| ✅ Pastel theme | Ready | Auto | 256-color pastel palette |
| ✅ Generic commands | Ready | Auto | Smart highlighting for any command |
| ✅ Auto-installer | Ready | `./install-theme.sh` | One-command setup |

## 🎯 Quick Start Checklist

- [ ] Download plugin files
- [ ] Run `chmod +x install-theme.sh`
- [ ] Run `./install-theme.sh` 
- [ ] Restart terminal or `source ~/.bashrc`
- [ ] Test with `theme demo`
- [ ] Try `highlight_cmd "ls -la"`
- [ ] Enjoy beautiful terminal! 🌈

---

**Created by Ben Promkaew** | Terminal Theme Plugin v1.0