#!/bin/bash

# Demo script for Terminal Theme Plugin
echo "🎨 Terminal Theme Plugin - Demo Showcase"
echo "========================================"
echo

echo "📋 1. Basic Command Highlighting:"
echo "   Input: ls -la /home/user"
echo "   Output:"
python3 terminal-theme-plugin.py highlight "ls -la /home/user"
echo

echo "📋 2. Git Command Highlighting:"
echo "   Input: git commit -m 'Add new feature'"
echo "   Output:"
python3 terminal-theme-plugin.py highlight "git commit -m 'Add new feature'"
echo

echo "📋 3. Copy Command with Background Blocks:"
echo "   Input: cp -r source/ destination/"
echo "   Output:"
python3 terminal-theme-plugin.py highlight "cp -r source/ destination/"
echo

echo "📋 4. Search Command:"
echo "   Input: grep -n 'pattern' *.txt"
echo "   Output:"
python3 terminal-theme-plugin.py highlight "grep -n 'pattern' *.txt"
echo

echo "📖 5. Command Structure Guide:"
echo "   For 'ls' command:"
python3 terminal-theme-plugin.py guide ls

echo "📖 6. Command Structure Guide:"
echo "   For 'git' command:"
python3 terminal-theme-plugin.py guide git

echo "🌈 7. Full Demo Mode:"
python3 terminal-theme-plugin.py demo

echo
echo "✨ Installation:"
echo "   1. Run: chmod +x install-theme.sh"
echo "   2. Run: ./install-theme.sh" 
echo "   3. Restart terminal or: source ~/.bashrc"
echo
echo "🚀 After installation, use:"
echo "   • highlight_cmd 'any command'"
echo "   • cmd_guide <command>"
echo "   • theme demo"