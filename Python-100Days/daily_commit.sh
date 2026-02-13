#!/bin/bash
# Quick Daily Workflow Script for Mac/Linux
# Usage: ./daily_commit.sh [day_number] "[topic_name]"
# Example: ./daily_commit.sh 3 "Variables and Data Types"

if [ $# -ne 2 ]; then
    echo "Usage: ./daily_commit.sh [day_number] \"[topic_name]\""
    echo "Example: ./daily_commit.sh 3 \"Variables and Data Types\""
    exit 1
fi

DAY=$1
TOPIC=$2

echo ""
echo "========================================"
echo "  100 Days of Python - Day $DAY"
echo "========================================"
echo ""

# Pad day number with zero if needed
FOLDER=$(printf "Day%02d" $DAY)

echo "📁 Working on $FOLDER..."
echo ""

# Run the practice file
echo "🐍 Running practice code..."
python3 $FOLDER/practice.py
echo ""

# Git operations
echo "📤 Committing to Git..."
git add .
git commit -m "Day $DAY - $TOPIC + practice completed"
echo ""

echo "🚀 Pushing to GitHub..."
git push
echo ""

echo "✅ Day $DAY complete! Great job! 🎉"
echo ""
