#!/bin/bash

# Terminal Theme Plugin Installer
# This script installs the colorful terminal theme plugin

set -e

PLUGIN_DIR="$HOME/.terminal-theme-plugin"
PLUGIN_FILE="terminal-theme-plugin.py"
CURRENT_DIR="$(pwd)"

# Colors for installer
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${PURPLE}🎨 Terminal Theme Plugin Installer 🎨${NC}"
echo -e "${CYAN}=====================================${NC}\n"

# Create plugin directory
echo -e "${YELLOW}📁 Creating plugin directory...${NC}"
mkdir -p "$PLUGIN_DIR"

# Copy plugin file
echo -e "${YELLOW}📋 Installing plugin files...${NC}"
cp "$CURRENT_DIR/$PLUGIN_FILE" "$PLUGIN_DIR/"
chmod +x "$PLUGIN_DIR/$PLUGIN_FILE"

# Create wrapper script
echo -e "${YELLOW}🔧 Creating wrapper script...${NC}"
cat > "$PLUGIN_DIR/theme" << 'EOF'
#!/bin/bash
python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" "$@"
EOF
chmod +x "$PLUGIN_DIR/theme"

# Create shell integration functions
echo -e "${YELLOW}⚙️  Creating shell integration...${NC}"

# Bash integration
cat > "$PLUGIN_DIR/bash-integration.sh" << 'EOF'
# Terminal Theme Plugin - Bash Integration

# Function to highlight commands
highlight_cmd() {
    if [ $# -eq 0 ]; then
        echo "Usage: highlight_cmd 'your command' [--theme=pastel|m365princess]"
        return 1
    fi
    local theme_arg=""
    if [ -n "$TERMINAL_THEME_STYLE" ]; then
        theme_arg="--theme=$TERMINAL_THEME_STYLE"
    fi
    python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" $theme_arg highlight "$*"
}

# Function to switch themes
theme_switch() {
    if [ $# -eq 0 ]; then
        echo "Usage: theme_switch <pastel|m365princess>"
        echo "Current theme: ${TERMINAL_THEME_STYLE:-pastel}"
        return 1
    fi
    export TERMINAL_THEME_STYLE="$1"
    echo "Theme switched to: $1"
    echo "Add 'export TERMINAL_THEME_STYLE=\"$1\"' to your shell config to make it permanent"
}

# Function to show command structure guide
cmd_guide() {
    if [ $# -eq 0 ]; then
        echo "Usage: cmd_guide <command>"
        return 1
    fi
    local theme_arg=""
    if [ -n "$TERMINAL_THEME_STYLE" ]; then
        theme_arg="--theme=$TERMINAL_THEME_STYLE"
    fi
    python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" $theme_arg guide "$1"
}

# Function to show demo
theme_demo() {
    local theme_arg=""
    if [ -n "$TERMINAL_THEME_STYLE" ]; then
        theme_arg="--theme=$TERMINAL_THEME_STYLE"
    fi
    python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" $theme_arg demo
}

# Enhanced prompt with colors
if [ -z "$THEME_PROMPT_INSTALLED" ]; then
    export THEME_PROMPT_INSTALLED=1
    
    # Pastel colors for prompt
    PASTEL_BLUE='\[\033[38;5;153m\]'
    PASTEL_GREEN='\[\033[38;5;157m\]'
    PASTEL_YELLOW='\[\033[38;5;229m\]'
    PASTEL_PURPLE='\[\033[38;5;183m\]'
    PASTEL_CYAN='\[\033[38;5;159m\]'
    RESET='\[\033[0m\]'
    
    # Beautiful pastel prompt
    export PS1="${PASTEL_BLUE}┌─[${PASTEL_GREEN}\u${PASTEL_BLUE}@${PASTEL_CYAN}\h${PASTEL_BLUE}]─[${PASTEL_YELLOW}\w${PASTEL_BLUE}]\n└─${PASTEL_PURPLE}\$${RESET} "
fi

# Aliases for quick access
alias hl='highlight_cmd'
alias guide='cmd_guide'
alias theme='python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py"'

echo "🎨 Terminal Theme Plugin loaded! Try: highlight_cmd 'ls -la' or theme_demo"
EOF

# Zsh integration
cat > "$PLUGIN_DIR/zsh-integration.sh" << 'EOF'
# Terminal Theme Plugin - Zsh Integration

# Function to highlight commands
highlight_cmd() {
    if [ $# -eq 0 ]; then
        echo "Usage: highlight_cmd 'your command'"
        return 1
    fi
    python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" highlight "$*"
}

# Function to show command structure guide
cmd_guide() {
    if [ $# -eq 0 ]; then
        echo "Usage: cmd_guide <command>"
        return 1
    fi
    python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" guide "$1"
}

# Function to show demo
theme_demo() {
    python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py" demo
}

# Enhanced prompt with colors
if [ -z "$THEME_PROMPT_INSTALLED" ]; then
    export THEME_PROMPT_INSTALLED=1
    
    # Enable colors
    autoload -U colors && colors
    
    # Pastel prompt for zsh
    PROMPT='%F{153}┌─[%F{157}%n%F{153}@%F{159}%m%F{153}]─[%F{229}%~%F{153}]
└─%F{183}%#%f '
fi

# Aliases for quick access
alias hl='highlight_cmd'
alias guide='cmd_guide'
alias theme='python3 "$HOME/.terminal-theme-plugin/terminal-theme-plugin.py"'

echo "🎨 Terminal Theme Plugin loaded! Try: highlight_cmd 'ls -la' or theme_demo"
EOF

# Function to add to shell config
add_to_shell_config() {
    local shell_config="$1"
    local integration_file="$2"
    local shell_name="$3"
    
    if [ -f "$shell_config" ]; then
        if ! grep -q "terminal-theme-plugin" "$shell_config"; then
            echo -e "${YELLOW}📝 Adding to $shell_name configuration...${NC}"
            echo "" >> "$shell_config"
            echo "# Terminal Theme Plugin" >> "$shell_config"
            echo "if [ -f \"$PLUGIN_DIR/$integration_file\" ]; then" >> "$shell_config"
            echo "    source \"$PLUGIN_DIR/$integration_file\"" >> "$shell_config"
            echo "fi" >> "$shell_config"
            echo -e "${GREEN}✅ Added to $shell_config${NC}"
        else
            echo -e "${BLUE}ℹ️  Already integrated with $shell_name${NC}"
        fi
    else
        echo -e "${YELLOW}⚠️  $shell_config not found, creating...${NC}"
        echo "# Terminal Theme Plugin" > "$shell_config"
        echo "if [ -f \"$PLUGIN_DIR/$integration_file\" ]; then" >> "$shell_config"
        echo "    source \"$PLUGIN_DIR/$integration_file\"" >> "$shell_config"
        echo "fi" >> "$shell_config"
        echo -e "${GREEN}✅ Created $shell_config with theme integration${NC}"
    fi
}

# Detect and integrate with shells
echo -e "${YELLOW}🐚 Integrating with shells...${NC}"

# Bash integration
add_to_shell_config "$HOME/.bashrc" "bash-integration.sh" "bash"

# Zsh integration  
add_to_shell_config "$HOME/.zshrc" "zsh-integration.sh" "zsh"

# Add to PATH
echo -e "${YELLOW}🛣️  Adding to PATH...${NC}"
if ! grep -q "$PLUGIN_DIR" "$HOME/.bashrc" 2>/dev/null; then
    echo "export PATH=\"\$PATH:$PLUGIN_DIR\"" >> "$HOME/.bashrc"
fi

if [ -f "$HOME/.zshrc" ] && ! grep -q "$PLUGIN_DIR" "$HOME/.zshrc" 2>/dev/null; then
    echo "export PATH=\"\$PATH:$PLUGIN_DIR\"" >> "$HOME/.zshrc"
fi

echo -e "\n${GREEN}🎉 Installation completed successfully!${NC}"
echo -e "${CYAN}=====================================\n${NC}"

echo -e "${PURPLE}📋 What's installed:${NC}"
echo -e "• Plugin files in: ${YELLOW}$PLUGIN_DIR${NC}"
echo -e "• Shell integration for bash and zsh"
echo -e "• Enhanced colorful prompts"
echo -e "• Command highlighting functions\n"

echo -e "${PURPLE}🚀 Quick start:${NC}"
echo -e "1. Restart your terminal or run: ${CYAN}source ~/.bashrc${NC}"
echo -e "2. Try: ${CYAN}theme demo${NC}"
echo -e "3. Highlight commands: ${CYAN}highlight_cmd 'ls -la /home'${NC}"
echo -e "4. Get command guides: ${CYAN}cmd_guide ls${NC}\n"

echo -e "${PURPLE}💡 Available commands:${NC}"
echo -e "• ${CYAN}theme${NC} - Main plugin interface"
echo -e "• ${CYAN}theme demo${NC} - Show demonstration"
echo -e "• ${CYAN}highlight_cmd 'command'${NC} - Highlight any command"
echo -e "• ${CYAN}cmd_guide <cmd>${NC} - Show command structure"
echo -e "• ${CYAN}hl${NC} - Short alias for highlight_cmd"
echo -e "• ${CYAN}guide${NC} - Short alias for cmd_guide\n"

echo -e "${GREEN}✨ Enjoy your beautiful terminal! ✨${NC}"