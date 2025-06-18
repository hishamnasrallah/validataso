#!/bin/bash

# surveychat Production Deployment Script
# This script sets up SSL certificates and deploys the production environment

set -e

echo "🚀 surveychat Production Deployment"
echo "====================================="

# Check if required environment variables are set
if [ -z "$DOMAIN" ]; then
    echo "❌ Error: DOMAIN environment variable is required"
    echo "Usage: DOMAIN=your-domain.com EMAIL=your@email.com ./deploy-prod.sh"
    exit 1
fi

if [ -z "$EMAIL" ]; then
    echo "❌ Error: EMAIL environment variable is required"
    echo "Usage: DOMAIN=your-domain.com EMAIL=your@email.com ./deploy-prod.sh"
    exit 1
fi

echo "📍 Domain: $DOMAIN"
echo "📧 Email: $EMAIL"

# Generate safe secrets (using hex to avoid special characters)
DB_PASSWORD=$(openssl rand -hex 16)
JWT_SECRET=$(openssl rand -hex 32)
JWT_SECRET_KEY=$(openssl rand -hex 32)
JWT_REFRESH_SECRET_KEY=$(openssl rand -hex 32)

# Create production environment file
cat > .env.prod << EOF
# Production Environment Variables
DOMAIN=${DOMAIN}
EMAIL=${EMAIL}

# Database Settings
POSTGRES_USER=postgres
POSTGRES_PASSWORD=${DB_PASSWORD}
POSTGRES_DB=surveychat

# JWT Security (Generated automatically)
JWT_SECRET=${JWT_SECRET}
JWT_SECRET_KEY=${JWT_SECRET_KEY}
JWT_REFRESH_SECRET_KEY=${JWT_REFRESH_SECRET_KEY}

# Google OAuth Settings (Update with your production domain)
GOOGLE_CLIENT_ID=213501088356-9luh591g00mi3l6qe2qgjib515qfei4o.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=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

# Ollama Settings
OLLAMA_BASE_URL=http://host.docker.internal:11434/v1
OLLAMA_MODEL=deepseek-r1:latest
EOF

echo "✅ Generated production environment file"

# Stop any existing containers
echo "🛑 Stopping existing containers..."
docker compose down 2>/dev/null || true

# Create nginx config with domain substitution
echo "🔧 Configuring nginx for domain: $DOMAIN"
envsubst '${DOMAIN}' < nginx/conf.d/default.conf > nginx/conf.d/default_prod.conf

# Start database first
echo "🗄️ Starting database..."
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d db

# Wait for database
echo "⏳ Waiting for database to be ready..."
sleep 10

# Start API and web-ui
echo "🖥️ Starting API and Web UI..."
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d api web-ui

# Wait for services
sleep 5

# Start nginx for initial certificate generation
echo "🌐 Starting nginx..."
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d nginx

# Generate SSL certificate
echo "🔒 Generating SSL certificate..."
docker compose -f docker-compose.prod.yml --env-file .env.prod run --rm certbot

# Restart nginx with SSL
echo "🔄 Restarting nginx with SSL..."
docker compose -f docker-compose.prod.yml --env-file .env.prod restart nginx

echo ""
echo "🎉 Deployment complete!"
echo "====================================="
echo "🌐 Your surveychat is now running at: https://$DOMAIN"
echo "🔐 SSL certificate generated and configured"
echo ""
echo "📋 Next steps:"
echo "1. Update Google OAuth settings:"
echo "   - Authorized JavaScript origins: https://$DOMAIN"
echo "   - Authorized redirect URIs: https://$DOMAIN/api/v1/auth/google/callback"
echo ""
echo "2. Point your domain's DNS A record to this server's IP"
echo ""
echo "3. Set up SSL certificate auto-renewal:"
echo "   Add to crontab: 0 12 * * * docker compose -f $PWD/docker-compose.prod.yml --env-file $PWD/.env.prod run --rm certbot renew"
echo ""
echo "🔄 To view logs: docker compose -f docker-compose.prod.yml logs -f"
echo "🛑 To stop: docker compose -f docker-compose.prod.yml down" 
