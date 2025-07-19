#!/bin/bash

# Demo script for Terminal Theme Plugin - Both Themes
echo "🎨 Terminal Theme Plugin - Dual Theme Showcase"
echo "=============================================="
echo

echo "📋 1. Pastel Theme Demo:"
echo "   Soft, easy-on-the-eyes colors"
echo "   ────────────────────────────────"
echo "   Input: ls -la /home/user"
echo "   Output:"
python3 terminal-theme-plugin.py --theme=pastel highlight "ls -la /home/user"
echo

echo "   Input: git commit -m 'Add new feature'"
echo "   Output:"
python3 terminal-theme-plugin.py --theme=pastel highlight "git commit -m 'Add new feature'"
echo

echo "   Input: docker run -it ubuntu:latest"
echo "   Output:"
python3 terminal-theme-plugin.py --theme=pastel highlight "docker run -it ubuntu:latest"
echo

echo "📋 2. M365Princess Theme Demo:"
echo "   Bright, vibrant M365Princess-inspired colors"
echo "   ────────────────────────────────────────────"
echo "   Input: ls -la /home/user"
echo "   Output:"
python3 terminal-theme-plugin.py --theme=m365princess highlight "ls -la /home/user"
echo

echo "   Input: git commit -m 'Add new feature'"
echo "   Output:"
python3 terminal-theme-plugin.py --theme=m365princess highlight "git commit -m 'Add new feature'"
echo

echo "   Input: docker run -it ubuntu:latest"
echo "   Output:"
python3 terminal-theme-plugin.py --theme=m365princess highlight "docker run -it ubuntu:latest"
echo

echo "📋 3. Theme Comparison - Side by Side:"
echo "   Command: grep -rn 'TODO' ."
echo "   ─────────────────────────────"
echo -n "   Pastel:      "
python3 terminal-theme-plugin.py --theme=pastel highlight "grep -rn 'TODO' ."
echo -n "   M365Princess: "
python3 terminal-theme-plugin.py --theme=m365princess highlight "grep -rn 'TODO' ."
echo

echo "📋 4. Full Demo Modes:"
echo

echo "🌸 Pastel Theme Full Demo:"
python3 terminal-theme-plugin.py --theme=pastel demo

echo
echo "👑 M365Princess Theme Full Demo:"
python3 terminal-theme-plugin.py --theme=m365princess demo

echo
echo "✨ Installation & Usage:"
echo "   1. Run: chmod +x install-theme.sh"
echo "   2. Run: ./install-theme.sh" 
echo "   3. Restart terminal or: source ~/.bashrc"
echo
echo "🚀 After installation:"
echo "   • theme_switch pastel      - Switch to pastel theme"
echo "   • theme_switch m365princess - Switch to M365Princess theme"
echo "   • highlight_cmd 'command'  - Highlight with current theme"
echo "   • theme themes             - Show available themes"
echo
echo "🎭 Current theme commands:"
echo "   • python3 terminal-theme-plugin.py --theme=pastel highlight 'command'"
echo "   • python3 terminal-theme-plugin.py --theme=m365princess demo"
echo "   • python3 terminal-theme-plugin.py themes"