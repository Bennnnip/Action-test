#!/usr/bin/env python3
"""
Terminal Theme Plugin - Colorful Command Structure Highlighter
A beautiful terminal theme that highlights command syntax with pastel colors
"""

import re
import sys
import os
from typing import Dict, List, Tuple, Optional

class PastelColors:
    """Multi-theme color palette for terminal output"""
    
    # Reset
    RESET = '\033[0m'
    
    # Pastel colors using 256-color mode
    PASTEL_PINK = '\033[38;5;217m'       # Light pink
    PASTEL_BLUE = '\033[38;5;153m'       # Light blue
    PASTEL_GREEN = '\033[38;5;157m'      # Light green
    PASTEL_YELLOW = '\033[38;5;229m'     # Light yellow
    PASTEL_PURPLE = '\033[38;5;183m'     # Light purple
    PASTEL_CYAN = '\033[38;5;159m'       # Light cyan
    PASTEL_ORANGE = '\033[38;5;223m'     # Light orange
    PASTEL_LAVENDER = '\033[38;5;189m'   # Light lavender
    
    # Bright versions for emphasis
    BRIGHT_PINK = '\033[38;5;213m'
    BRIGHT_BLUE = '\033[38;5;117m'
    BRIGHT_GREEN = '\033[38;5;120m'
    BRIGHT_YELLOW = '\033[38;5;226m'
    BRIGHT_PURPLE = '\033[38;5;177m'
    
    # Background colors for blocks
    BG_PASTEL_PINK = '\033[48;5;224m'
    BG_PASTEL_BLUE = '\033[48;5;195m'
    BG_PASTEL_GREEN = '\033[48;5;194m'
    BG_PASTEL_YELLOW = '\033[48;5;230m'
    
    # M365Princess-inspired colors (bright and vibrant)
    PRINCESS_PURPLE = '\033[38;5;129m'   # Bright purple (#c386f1)
    PRINCESS_PINK = '\033[38;5;199m'     # Hot pink (#ff479c)
    PRINCESS_YELLOW = '\033[38;5;226m'   # Bright yellow (#fffb38)
    PRINCESS_GREEN = '\033[38;5;78m'     # Bright green (#6CA35E)
    PRINCESS_TEAL = '\033[38;5;37m'      # Bright teal (#2e9599)
    PRINCESS_RED = '\033[38;5;196m'      # Error red (#f1184c)
    
    # M365Princess background colors
    BG_PRINCESS_PURPLE = '\033[48;5;129m'
    BG_PRINCESS_PINK = '\033[48;5;199m'
    BG_PRINCESS_YELLOW = '\033[48;5;226m'
    BG_PRINCESS_GREEN = '\033[48;5;78m'
    BG_PRINCESS_TEAL = '\033[48;5;37m'

class CommandHighlighter:
    """Main class for highlighting terminal commands"""
    
    def __init__(self, theme='pastel'):
        self.colors = PastelColors()
        self.theme = theme
        self.command_patterns = self._init_command_patterns()
        
    def _init_command_patterns(self) -> Dict[str, Dict]:
        """Initialize command patterns for different utilities"""
        return {
            'ls': {
                'command': self.colors.BRIGHT_BLUE,
                'options': self.colors.PASTEL_GREEN,
                'path': self.colors.PASTEL_YELLOW,
                'pattern': r'^(ls)\s*([^/\s]*)\s*(.*)$'
            },
            'cd': {
                'command': self.colors.BRIGHT_PINK,
                'path': self.colors.PASTEL_CYAN,
                'pattern': r'^(cd)\s+(.+)$'
            },
            'cp': {
                'command': self.colors.BRIGHT_GREEN,
                'options': self.colors.PASTEL_PURPLE,
                'source': self.colors.PASTEL_YELLOW,
                'dest': self.colors.PASTEL_ORANGE,
                'pattern': r'^(cp)\s*([^/\s]*)\s*(\S+)\s+(.+)$'
            },
            'mv': {
                'command': self.colors.BRIGHT_GREEN,
                'options': self.colors.PASTEL_PURPLE,
                'source': self.colors.PASTEL_YELLOW,
                'dest': self.colors.PASTEL_ORANGE,
                'pattern': r'^(mv)\s*([^/\s]*)\s*(\S+)\s+(.+)$'
            },
            'grep': {
                'command': self.colors.BRIGHT_YELLOW,
                'options': self.colors.PASTEL_GREEN,
                'pattern': self.colors.PASTEL_PINK,
                'files': self.colors.PASTEL_CYAN,
                'pattern_regex': r'^(grep)\s*([^"\']*)\s*(["\'].*?["\']|\S+)\s*(.*)$'
            },
            'find': {
                'command': self.colors.BRIGHT_PURPLE,
                'path': self.colors.PASTEL_YELLOW,
                'options': self.colors.PASTEL_GREEN,
                'pattern': r'^(find)\s+(\S+)\s*(.*)$'
            },
            'git': {
                'command': self.colors.BRIGHT_PINK,
                'subcommand': self.colors.PASTEL_LAVENDER,
                'options': self.colors.PASTEL_GREEN,
                'args': self.colors.PASTEL_YELLOW,
                'pattern': r'^(git)\s+(\w+)\s*([^/\s]*)\s*(.*)$'
            }
        }
    
    def highlight_command(self, command_line: str) -> str:
        """Highlight a command line with appropriate colors"""
        command_line = command_line.strip()
        
        if not command_line:
            return command_line
            
        # Apply theme-specific highlighting
        if self.theme == 'm365princess':
            return self._highlight_m365_princess_style(command_line)
        else:
            return self._highlight_pastel_style(command_line)
    
    def _highlight_pastel_style(self, command_line: str) -> str:
        """Original pastel highlighting style"""
        # Extract the base command
        base_command = command_line.split()[0] if command_line.split() else ""
        
        # Check if we have a specific highlighter for this command
        if base_command in self.command_patterns:
            return self._highlight_specific_command(command_line, base_command)
        else:
            return self._highlight_generic_command(command_line)
    
    def _highlight_m365_princess_style(self, command_line: str) -> str:
        """M365Princess-inspired highlighting with bright colors"""
        parts = command_line.split()
        if not parts:
            return command_line
        
        # Command in bright princess pink
        highlighted = f"{self.colors.BG_PRINCESS_PINK}\033[38;5;255m{parts[0]}{self.colors.RESET}"
        
        for part in parts[1:]:
            if part.startswith('-'):
                # Options in bright purple
                highlighted += f" {self.colors.BG_PRINCESS_PURPLE}\033[38;5;255m{part}{self.colors.RESET}"
            elif part.startswith('/') or '/' in part:
                # Paths in bright yellow
                highlighted += f" {self.colors.BG_PRINCESS_YELLOW}\033[38;5;16m{part}{self.colors.RESET}"
            else:
                # Arguments in bright teal
                highlighted += f" {self.colors.BG_PRINCESS_TEAL}\033[38;5;255m{part}{self.colors.RESET}"
        
        return highlighted
    
    def _highlight_specific_command(self, command_line: str, command: str) -> str:
        """Highlight specific known commands"""
        pattern_info = self.command_patterns[command]
        
        if command == 'ls':
            return self._highlight_ls(command_line, pattern_info)
        elif command == 'cd':
            return self._highlight_cd(command_line, pattern_info)
        elif command in ['cp', 'mv']:
            return self._highlight_copy_move(command_line, pattern_info)
        elif command == 'grep':
            return self._highlight_grep(command_line, pattern_info)
        elif command == 'find':
            return self._highlight_find(command_line, pattern_info)
        elif command == 'git':
            return self._highlight_git(command_line, pattern_info)
        else:
            return self._highlight_generic_command(command_line)
    
    def _highlight_ls(self, command_line: str, pattern_info: Dict) -> str:
        """Highlight ls command: ls [options] [path]"""
        parts = command_line.split()
        if len(parts) == 1:
            return f"{pattern_info['command']}{parts[0]}{self.colors.RESET}"
        
        highlighted = f"{pattern_info['command']}{parts[0]}{self.colors.RESET}"
        
        for i, part in enumerate(parts[1:], 1):
            if part.startswith('-'):
                highlighted += f" {self.colors.BG_PASTEL_GREEN}{pattern_info['options']}{part}{self.colors.RESET}"
            else:
                highlighted += f" {self.colors.BG_PASTEL_YELLOW}{pattern_info['path']}{part}{self.colors.RESET}"
        
        return highlighted
    
    def _highlight_cd(self, command_line: str, pattern_info: Dict) -> str:
        """Highlight cd command: cd [path]"""
        parts = command_line.split(None, 1)
        if len(parts) == 1:
            return f"{pattern_info['command']}{parts[0]}{self.colors.RESET}"
        
        return (f"{pattern_info['command']}{parts[0]}{self.colors.RESET} "
                f"{self.colors.BG_PASTEL_BLUE}{pattern_info['path']}{parts[1]}{self.colors.RESET}")
    
    def _highlight_copy_move(self, command_line: str, pattern_info: Dict) -> str:
        """Highlight cp/mv commands: cp/mv [options] source dest"""
        parts = command_line.split()
        if len(parts) < 3:
            return self._highlight_generic_command(command_line)
        
        highlighted = f"{pattern_info['command']}{parts[0]}{self.colors.RESET}"
        
        # Find where options end and files begin
        file_start = 1
        for i, part in enumerate(parts[1:], 1):
            if not part.startswith('-'):
                file_start = i
                break
            highlighted += f" {self.colors.BG_PASTEL_GREEN}{pattern_info['options']}{part}{self.colors.RESET}"
        
        # Highlight source and destination
        if file_start < len(parts):
            highlighted += f" {self.colors.BG_PASTEL_YELLOW}{pattern_info['source']}{parts[file_start]}{self.colors.RESET}"
        if file_start + 1 < len(parts):
            highlighted += f" {self.colors.BG_PASTEL_PINK}{pattern_info['dest']}{parts[file_start + 1]}{self.colors.RESET}"
        
        return highlighted
    
    def _highlight_grep(self, command_line: str, pattern_info: Dict) -> str:
        """Highlight grep command: grep [options] pattern [files]"""
        parts = command_line.split()
        if len(parts) < 2:
            return self._highlight_generic_command(command_line)
        
        highlighted = f"{pattern_info['command']}{parts[0]}{self.colors.RESET}"
        
        i = 1
        # Options
        while i < len(parts) and parts[i].startswith('-'):
            highlighted += f" {self.colors.BG_PASTEL_GREEN}{pattern_info['options']}{parts[i]}{self.colors.RESET}"
            i += 1
        
        # Pattern
        if i < len(parts):
            highlighted += f" {self.colors.BG_PASTEL_PINK}{pattern_info['pattern']}{parts[i]}{self.colors.RESET}"
            i += 1
        
        # Files
        while i < len(parts):
            highlighted += f" {pattern_info['files']}{parts[i]}{self.colors.RESET}"
            i += 1
        
        return highlighted
    
    def _highlight_find(self, command_line: str, pattern_info: Dict) -> str:
        """Highlight find command: find [path] [options]"""
        parts = command_line.split()
        if len(parts) < 2:
            return f"{pattern_info['command']}{command_line}{self.colors.RESET}"
        
        highlighted = f"{pattern_info['command']}{parts[0]}{self.colors.RESET}"
        highlighted += f" {self.colors.BG_PASTEL_YELLOW}{pattern_info['path']}{parts[1]}{self.colors.RESET}"
        
        for part in parts[2:]:
            highlighted += f" {pattern_info['options']}{part}{self.colors.RESET}"
        
        return highlighted
    
    def _highlight_git(self, command_line: str, pattern_info: Dict) -> str:
        """Highlight git command: git [subcommand] [options] [args]"""
        parts = command_line.split()
        if len(parts) < 2:
            return f"{pattern_info['command']}{command_line}{self.colors.RESET}"
        
        highlighted = f"{pattern_info['command']}{parts[0]}{self.colors.RESET}"
        highlighted += f" {self.colors.BG_PASTEL_BLUE}{pattern_info['subcommand']}{parts[1]}{self.colors.RESET}"
        
        for part in parts[2:]:
            if part.startswith('-'):
                highlighted += f" {self.colors.BG_PASTEL_GREEN}{pattern_info['options']}{part}{self.colors.RESET}"
            else:
                highlighted += f" {pattern_info['args']}{part}{self.colors.RESET}"
        
        return highlighted
    
    def _highlight_generic_command(self, command_line: str) -> str:
        """Generic highlighting for unknown commands"""
        parts = command_line.split()
        if not parts:
            return command_line
        
        # Command in bright blue
        highlighted = f"{self.colors.BRIGHT_BLUE}{parts[0]}{self.colors.RESET}"
        
        for part in parts[1:]:
            if part.startswith('-'):
                # Options in pastel green with background
                highlighted += f" {self.colors.BG_PASTEL_GREEN}{self.colors.PASTEL_GREEN}{part}{self.colors.RESET}"
            elif part.startswith('/') or '/' in part:
                # Paths in pastel yellow
                highlighted += f" {self.colors.PASTEL_YELLOW}{part}{self.colors.RESET}"
            else:
                # Arguments in pastel cyan
                highlighted += f" {self.colors.PASTEL_CYAN}{part}{self.colors.RESET}"
        
        return highlighted
    
    def create_structure_guide(self, command: str) -> str:
        """Create a visual structure guide for a command"""
        guides = {
            'ls': f"""
{self.colors.BRIGHT_BLUE}ls{self.colors.RESET} structure:
├── {self.colors.BG_PASTEL_GREEN}{self.colors.PASTEL_GREEN}[options]{self.colors.RESET} (like -l, -a, -h)
└── {self.colors.BG_PASTEL_YELLOW}{self.colors.PASTEL_YELLOW}[path]{self.colors.RESET} (directory or file)

Example: {self.highlight_command('ls -la /home/user')}
""",
            'cp': f"""
{self.colors.BRIGHT_GREEN}cp{self.colors.RESET} structure:
├── {self.colors.BG_PASTEL_GREEN}{self.colors.PASTEL_GREEN}[options]{self.colors.RESET} (like -r, -v, -i)
├── {self.colors.BG_PASTEL_YELLOW}{self.colors.PASTEL_YELLOW}source{self.colors.RESET} (file/directory to copy)
└── {self.colors.BG_PASTEL_PINK}{self.colors.PASTEL_PINK}destination{self.colors.RESET} (where to copy)

Example: {self.highlight_command('cp -r /source/dir /dest/dir')}
""",
            'git': f"""
{self.colors.BRIGHT_PINK}git{self.colors.RESET} structure:
├── {self.colors.BG_PASTEL_BLUE}{self.colors.PASTEL_LAVENDER}subcommand{self.colors.RESET} (add, commit, push, etc.)
├── {self.colors.BG_PASTEL_GREEN}{self.colors.PASTEL_GREEN}[options]{self.colors.RESET} (like -m, --force)
└── {self.colors.PASTEL_YELLOW}[arguments]{self.colors.RESET} (files, messages, etc.)

Example: {self.highlight_command('git commit -m "Update feature"')}
"""
        }
        return guides.get(command, f"No structure guide available for '{command}'")


class TerminalThemePlugin:
    """Main plugin class"""
    
    def __init__(self, theme='pastel'):
        self.theme = theme
        self.highlighter = CommandHighlighter(theme)
        self.colors = PastelColors()
        
    def show_welcome(self):
        """Display welcome message with color samples"""
        if self.theme == 'm365princess':
            header_bg = self.colors.BG_PRINCESS_PINK
            title = "🎨 Terminal Theme Plugin - M365Princess Edition 🎨"
            info_color = self.colors.PRINCESS_TEAL
            usage_color = self.colors.PRINCESS_GREEN
        else:
            header_bg = self.colors.BG_PASTEL_PINK
            title = "🎨 Terminal Theme Plugin - Pastel Edition 🎨"
            info_color = self.colors.PASTEL_BLUE
            usage_color = self.colors.PASTEL_GREEN
            
        print(f"""
{header_bg}                                                    {self.colors.RESET}
{header_bg}   {title}   {self.colors.RESET}
{header_bg}                                                    {self.colors.RESET}

{info_color}Available commands for highlighting:{self.colors.RESET}
• {self.colors.BRIGHT_BLUE}ls{self.colors.RESET}, {self.colors.BRIGHT_PINK}cd{self.colors.RESET}, {self.colors.BRIGHT_GREEN}cp{self.colors.RESET}, {self.colors.BRIGHT_GREEN}mv{self.colors.RESET}
• {self.colors.BRIGHT_YELLOW}grep{self.colors.RESET}, {self.colors.BRIGHT_PURPLE}find{self.colors.RESET}, {self.colors.BRIGHT_PINK}git{self.colors.RESET}
• Generic highlighting for other commands

{usage_color}Usage:{self.colors.RESET}
  python3 terminal-theme-plugin.py highlight "your command"
  python3 terminal-theme-plugin.py guide ls
  python3 terminal-theme-plugin.py demo
  python3 terminal-theme-plugin.py --theme=m365princess demo

{info_color}Available themes:{self.colors.RESET} pastel, m365princess
""")
    
    def demo_mode(self):
        """Show demonstration of various command highlighting"""
        if self.theme == 'm365princess':
            demo_bg = self.colors.BG_PRINCESS_YELLOW
            prompt_color = self.colors.PRINCESS_PURPLE
            end_color = self.colors.PRINCESS_GREEN
        else:
            demo_bg = self.colors.BG_PASTEL_BLUE
            prompt_color = self.colors.PASTEL_PURPLE
            end_color = self.colors.PASTEL_GREEN
            
        print(f"\n{demo_bg}📋 Command Highlighting Demo ({self.theme.title()} Theme){self.colors.RESET}\n")
        
        demo_commands = [
            "ls -la /home/user",
            "cd ~/Documents",
            "cp -r source/ destination/",
            "mv file.txt backup/",
            "grep -n 'pattern' file.txt",
            "find /home -name '*.py'",
            "git commit -m 'Add new feature'",
            "docker run -it ubuntu:latest",
            "npm install --save package-name"
        ]
        
        for cmd in demo_commands:
            print(f"{prompt_color}${self.colors.RESET} {self.highlighter.highlight_command(cmd)}")
        
        print(f"\n{end_color}✨ Beautiful, isn't it?{self.colors.RESET}")


def main():
    """Main function"""
    # Parse theme argument
    theme = 'pastel'  # default
    args = sys.argv[1:]
    
    # Check for theme argument
    theme_args = [arg for arg in args if arg.startswith('--theme=')]
    if theme_args:
        theme = theme_args[0].split('=')[1]
        args = [arg for arg in args if not arg.startswith('--theme=')]
    
    plugin = TerminalThemePlugin(theme)
    
    if len(args) == 0:
        plugin.show_welcome()
        return
    
    command = args[0].lower()
    
    if command == "demo":
        plugin.demo_mode()
    elif command == "highlight" and len(args) > 1:
        cmd_to_highlight = " ".join(args[1:])
        print(plugin.highlighter.highlight_command(cmd_to_highlight))
    elif command == "guide" and len(args) > 1:
        guide_cmd = args[1]
        print(plugin.highlighter.create_structure_guide(guide_cmd))
    elif command == "themes":
        print(f"""
{plugin.colors.BRIGHT_BLUE}📋 Available Themes:{plugin.colors.RESET}

{plugin.colors.PASTEL_GREEN}pastel{plugin.colors.RESET} - Soft, easy-on-the-eyes pastel colors (default)
{plugin.colors.PRINCESS_PINK}m365princess{plugin.colors.RESET} - Bright, vibrant M365Princess-inspired colors

{plugin.colors.PASTEL_BLUE}Usage:{plugin.colors.RESET}
  python3 terminal-theme-plugin.py --theme=pastel demo
  python3 terminal-theme-plugin.py --theme=m365princess highlight "git commit -m 'Update'"
""")
    else:
        plugin.show_welcome()


if __name__ == "__main__":
    main()