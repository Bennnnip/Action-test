# 🎨 Oh-My-Posh M365Princess Theme Reference

## 📋 Overview

The **M365Princess** theme is a vibrant, colorful oh-my-posh theme that exemplifies the "princess" aesthetic with bright, striking colors and a PowerLine-style layout. This theme is inspired by the popular theme shared by Scott Hanselman and represents a modern, visually appealing approach to terminal customization.

## 🌈 Color Palette Analysis

Based on the oh-my-posh theme structure and popular implementations like Scott Hanselman's theme, the M365Princess theme typically uses:

### Primary Colors
```json
{
  "session": "#c386f1",      // Purple/lavender for user info
  "path": "#ff479c",         // Hot pink for current directory  
  "git": "#fffb38",          // Bright yellow for git status
  "dotnet": "#6CA35E",       // Green for .NET version
  "root": "#ffff66",         // Light yellow for admin/root
  "exit": "#2e9599"          // Teal for command status
}
```

### Text Colors
```json
{
  "foreground_primary": "#ffffff",   // White text on colored backgrounds
  "foreground_dark": "#193549",      // Dark text on light backgrounds
  "error_color": "#f1184c"           // Red for errors
}
```

## 🔧 Theme Structure

### JSON Configuration Format
```json
{
  "$schema": "https://raw.githubusercontent.com/JanDeDobbeleer/oh-my-posh/main/themes/schema.json",
  "version": 2,
  "final_space": true,
  "console_title_template": "{{ .Shell }} in {{ .Folder }}",
  "blocks": [
    {
      "type": "prompt",
      "alignment": "left",
      "segments": [
        // Segments defined here
      ]
    }
  ]
}
```

### Key Segments

#### 1. Session Segment (User@Computer)
```json
{
  "type": "session",
  "style": "diamond",
  "foreground": "#ffffff",
  "background": "#c386f1",
  "leading_diamond": "\uE0B6",
  "trailing_diamond": "\uE0B0",
  "template": " {{ .UserName }}@{{ .HostName }} "
}
```

#### 2. Path Segment (Current Directory)
```json
{
  "type": "path", 
  "style": "powerline",
  "foreground": "#ffffff",
  "background": "#ff479c",
  "powerline_symbol": "\uE0B0",
  "properties": {
    "style": "folder",
    "folder_separator_icon": " \uE0B1 "
  },
  "template": " \uF74A {{ .Path }} "
}
```

#### 3. Git Segment (Version Control)
```json
{
  "type": "git",
  "style": "powerline", 
  "foreground": "#193549",
  "background": "#fffb38",
  "powerline_symbol": "\uE0B0",
  "properties": {
    "fetch_status": true,
    "fetch_upstream_icon": true
  },
  "template": " \uE709 {{ .HEAD }}{{ if .BranchStatus }} {{ .BranchStatus }}{{ end }} "
}
```

#### 4. Exit Status Segment (Command Result)
```json
{
  "type": "exit",
  "style": "diamond",
  "foreground": "#ffffff", 
  "background": "#2e9599",
  "background_templates": [
    "{{ if gt .Code 0 }}#f1184c{{ end }}"
  ],
  "leading_diamond": "\uE0B0",
  "trailing_diamond": "\uE0B4",
  "template": " \uE23A {{ if gt .Code 0 }}\uF00D{{ else }}\uF42E{{ end }} "
}
```

## 🎭 Visual Elements

### PowerLine Symbols
- `\uE0B0` - Right-pointing triangle (main separator)
- `\uE0B4` - Right-pointing triangle (end cap) 
- `\uE0B6` - Left-pointing triangle (start cap)
- `\uE0B1` - Thin right-pointing triangle

### Icons (Nerd Fonts)
- `\uF74A` - Folder icon
- `\uE709` - Git/GitHub icon  
- `\uE23A` - Heart icon (status)
- `\uF42E` - Check mark (success)
- `\uF00D` - X mark (failure)

## 🔄 Comparison with Our Terminal Theme Plugin

### Similarities
| Feature | M365Princess | Our Plugin |
|---------|--------------|------------|
| **Colorful Design** | ✅ Bright, vibrant colors | ✅ Pastel colors |
| **Command Structure** | ✅ Segments for different info | ✅ Command syntax highlighting |
| **Git Integration** | ✅ Git status display | ✅ Git command highlighting |
| **Visual Separation** | ✅ PowerLine symbols | ✅ Background blocks |
| **Status Indicators** | ✅ Exit code colors | ✅ Error highlighting |

### Differences
| Aspect | M365Princess | Our Plugin |
|--------|--------------|------------|
| **Scope** | Prompt theming only | Command highlighting + prompt |
| **Approach** | Static prompt segments | Dynamic command parsing |
| **Color Style** | Bright/neon colors | Soft pastel colors |
| **Target** | Shell prompt | Command line input |
| **Dependencies** | oh-my-posh binary | Python 3 + shell integration |

## 🎨 Adapting M365Princess Style to Our Plugin

### Color Translation
We can adapt the M365Princess colors to our pastel plugin:

```python
class M365PrincessInspiredColors:
    """M365Princess-inspired colors adapted for pastel theme"""
    
    # Adapted from M365Princess bright colors to pastel versions
    PASTEL_PRINCESS_PURPLE = '\033[38;5;182m'    # Softer version of #c386f1
    PASTEL_PRINCESS_PINK = '\033[38;5;211m'      # Softer version of #ff479c  
    PASTEL_PRINCESS_YELLOW = '\033[38;5;228m'    # Softer version of #fffb38
    PASTEL_PRINCESS_GREEN = '\033[38;5;151m'     # Softer version of #6CA35E
    PASTEL_PRINCESS_TEAL = '\033[38;5;116m'      # Softer version of #2e9599
    
    # Background blocks
    BG_PRINCESS_PURPLE = '\033[48;5;225m'
    BG_PRINCESS_PINK = '\033[48;5;224m'  
    BG_PRINCESS_YELLOW = '\033[48;5;230m'
    BG_PRINCESS_GREEN = '\033[48;5;194m'
```

### Prompt Style Integration
Create an M365Princess-inspired prompt for our plugin:

```bash
# M365Princess-inspired prompt style
M365_PROMPT_STYLE='\[\033[38;5;182m\]┌─[\[\033[38;5;211m\]\u\[\033[38;5;182m\]@\[\033[38;5;116m\]\h\[\033[38;5;182m\]]─[\[\033[38;5;228m\]\w\[\033[38;5;182m\]]
└─\[\033[38;5;211m\]♥\[\033[0m\] '
```

## 🚀 Creating an M365Princess Plugin Extension

Here's how to add M365Princess styling to our plugin:

### 1. Add M365Princess Color Mode
```python
# Add to terminal-theme-plugin.py
def init_m365_princess_mode(self):
    """Initialize M365Princess color scheme"""
    self.colors.BRIGHT_PINK = '\033[38;5;199m'      # Hot pink
    self.colors.BRIGHT_PURPLE = '\033[38;5;129m'    # Bright purple  
    self.colors.BRIGHT_YELLOW = '\033[38;5;226m'    # Bright yellow
    self.colors.BRIGHT_TEAL = '\033[38;5;37m'       # Bright teal
    
    # Princess-style backgrounds
    self.colors.BG_PRINCESS_PINK = '\033[48;5;199m'
    self.colors.BG_PRINCESS_PURPLE = '\033[48;5;129m'
    self.colors.BG_PRINCESS_YELLOW = '\033[48;5;226m'
```

### 2. M365Princess Command Style
```python
def highlight_m365_princess_style(self, command_line: str) -> str:
    """Highlight commands in M365Princess style"""
    parts = command_line.split()
    if not parts:
        return command_line
    
    # Command in hot pink
    highlighted = f"{self.colors.BG_PRINCESS_PINK}{parts[0]}{self.colors.RESET}"
    
    for part in parts[1:]:
        if part.startswith('-'):
            # Options in bright purple
            highlighted += f" {self.colors.BG_PRINCESS_PURPLE}{part}{self.colors.RESET}"
        else:
            # Args in bright yellow  
            highlighted += f" {self.colors.BG_PRINCESS_YELLOW}{part}{self.colors.RESET}"
    
    return highlighted
```

### 3. Usage Example
```bash
# Enable M365Princess mode
python3 terminal-theme-plugin.py highlight --style=m365princess "git commit -m 'Update'"

# Result: [HOT_PINK_BG]git[RESET] [PURPLE_BG]commit[RESET] [PURPLE_BG]-m[RESET] [YELLOW_BG]'Update'[RESET]
```

## 📊 Installation & Usage Comparison

### Oh-My-Posh M365Princess Setup
```bash
# Install oh-my-posh
winget install JanDeDobbeleer.OhMyPosh -s winget

# Set M365Princess theme
oh-my-posh init pwsh --config "$env:POSH_THEMES_PATH\M365Princess.omp.json" | Invoke-Expression

# Add to PowerShell profile
Add-Content $PROFILE "oh-my-posh init pwsh --config '$env:POSH_THEMES_PATH\M365Princess.omp.json' | Invoke-Expression"
```

### Our Plugin Setup (M365Princess Style)
```bash
# Install our plugin with M365Princess styling
chmod +x install-theme.sh
./install-theme.sh

# Enable M365Princess mode
echo 'export TERMINAL_THEME_STYLE="m365princess"' >> ~/.bashrc
source ~/.bashrc

# Use M365Princess-inspired highlighting
highlight_cmd --style=m365princess "docker run -it ubuntu"
```

## 🎯 Best Practices

### When to Use M365Princess Style
- **Development environments** where visual appeal matters
- **Presentation/demo** situations 
- **Personal terminals** where you want maximum visual impact
- **Creative/design work** environments

### When to Use Our Pastel Plugin
- **Professional environments** requiring subtle styling
- **Extended terminal sessions** where eye strain is a concern
- **Command learning** situations where structure clarity matters
- **Team environments** with diverse preferences

## 🔮 Future Enhancements

### Potential M365Princess Plugin Features
1. **Theme switching**: `theme set m365princess` vs `theme set pastel`
2. **Intensity controls**: `theme brightness high|medium|low`
3. **Custom color picker**: Define your own princess palette
4. **Animation effects**: Subtle color transitions
5. **Context awareness**: Different colors for different directories

### Integration Possibilities
```python
# Example: Smart theme switching
def auto_detect_theme_preference():
    """Detect appropriate theme based on environment"""
    if os.getenv('TERMINAL_EMULATOR') == 'vscode':
        return 'pastel'  # VS Code integrated terminal
    elif os.getenv('TERM_PROGRAM') == 'Hyper':
        return 'm365princess'  # Hyper terminal loves colors
    else:
        return 'auto'  # Detect based on terminal capabilities
```

---

## 📚 Resources

- **Oh-My-Posh Documentation**: https://ohmyposh.dev/
- **M365Princess Theme Gallery**: https://ohmyposh.dev/docs/themes
- **Scott Hanselman's Blog**: https://www.hanselman.com/
- **Nerd Fonts**: https://nerdfonts.com/
- **PowerLine Symbols**: https://github.com/powerline/powerline

## 🎉 Conclusion

The M365Princess theme represents the "maximum visual impact" approach to terminal theming, while our pastel plugin takes a "professional elegance" approach. Both have their place, and understanding the M365Princess style helps us appreciate different aesthetics in terminal customization.

The key insight is that terminal theming is about **personal expression** and **functional enhancement** - whether you prefer the bold statement of M365Princess or the subtle sophistication of pastels, both approaches make the terminal a more enjoyable place to work.

---

**Created by Ben Promkaew** | Terminal Theme Plugin Reference v1.0