# XDG mean Base Directory Specification
export XDG_CONFIG_HOME="$HOME/.config"
export ZDOTDIR="$XDG_CONFIG_HOME/zsh"

export USER_BIN="${HOME}/.local/bin"
export EDITOR="nvim"
export VISUAL="nvim"

# Path to your oh-my-zsh installation.
export ZSH="$HOME/.config/zsh/.oh-my-zsh"

# Add RVM to PATH for scripting. Make sure this is the last PATH variable change.
export PATH="$PATH:$HOME/.rvm/bin"

export PYTHONSTARTUP="$HOME/.config/python/python_prompt.py"

# Vibe : home déplacé dans ~/.config (versionné avec les dotfiles)
export VIBE_HOME="$XDG_CONFIG_HOME/vibe"
