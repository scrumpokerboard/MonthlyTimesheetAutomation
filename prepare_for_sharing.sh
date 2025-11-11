#!/bin/bash

echo "========================================"
echo "Preparing Package for Sharing"
echo "========================================"
echo ""

# Remove sensitive config file
if [ -f "config.json" ]; then
    echo "✓ Removing config.json (contains sensitive data)"
    rm config.json
else
    echo "✓ config.json already removed"
fi

# Remove log files
if [ -f "scheduler.log" ]; then
    echo "✓ Removing scheduler.log"
    rm scheduler.log
fi

if [ -f "scheduler_error.log" ]; then
    echo "✓ Removing scheduler_error.log"
    rm scheduler_error.log
fi

# Remove Python cache
if [ -d "__pycache__" ]; then
    echo "✓ Removing __pycache__"
    rm -rf __pycache__
fi

# Ensure template exists
if [ ! -f "config.template.json" ]; then
    echo "⚠ Warning: config.template.json not found!"
else
    echo "✓ config.template.json present"
fi

echo ""
echo "========================================"
echo "Package Ready for Sharing!"
echo "========================================"
echo ""
echo "Files included:"
echo "  • All Python scripts"
echo "  • config.template.json (template)"
echo "  • README.md (full documentation)"
echo "  • QUICK_START.md (quick guide)"
echo "  • requirements.txt (dependencies)"
echo "  • setup scripts for Mac/Windows"
echo ""
echo "Your config.json has been removed for security."
echo "Recipients will create their own config.json"
echo "from config.template.json"
echo ""
echo "You can now share this folder safely!"
echo ""
