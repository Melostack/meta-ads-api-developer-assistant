#!/bin/bash

# Setup script for Meta Ads API Developer Assistant

echo "🚀 Setting up Meta Ads API Developer Assistant..."

# 1. Create necessary directories
mkdir -p saved_code saved_csv examples/python examples/n8n

# 2. Check for Python and install dependencies
if command -v pip3 &> /dev/null
then
    echo "📦 Installing Python dependencies..."
    pip3 install requests facebook-business
else
    echo "❌ Error: pip3 is not installed. Please install Python 3 and pip."
    exit 1
fi

echo "✅ Setup complete! You can now use the Meta Ads Assistant."
echo "💡 Remember to set your META_ACCESS_TOKEN and META_AD_ACCOUNT_ID environment variables."
