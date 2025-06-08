# 🚀 SurveyChat Production Deployment

Quick production deployment with automatic HTTPS/SSL certificates using Let's Encrypt.

## ⚡ Quick Deploy (5 minutes)

### 1. Prerequisites

- **Domain**: Point your domain's A record to your server's IP
- **Server**: Ubuntu/Debian server with Docker and Docker Compose
- **Ports**: 80 and 443 open for HTTP/HTTPS

### 2. One-Command Deployment

```bash
# Clone and deploy
git clone <your-repo-url>
cd surveychat

# Deploy with your domain
DOMAIN=your-domain.com EMAIL=your@email.com ./deploy-prod.sh
```

That's it! The script will:
- ✅ Generate SSL certificates automatically
- ✅ Configure nginx with HTTPS
- ✅ Set up production database
- ✅ Start all services with security headers
- ✅ Generate secure random passwords/secrets

## 🔧 Manual Setup (if needed)

### 1. Update Google OAuth

In [Google Cloud Console](https://console.cloud.google.com/apis/credentials):

**Authorized JavaScript origins:**
```
https://your-domain.com
```

**Authorized redirect URIs:**
```
https://your-domain.com/api/v1/auth/google/callback
```

### 2. Configure Ollama (Optional)

If using external Ollama, update in `.env.prod`:
```bash
OLLAMA_BASE_URL=https://your-ollama-server.com/v1
OLLAMA_MODEL=deepseek-r1:latest
```

## 📋 Production Features

- **🔒 HTTPS/SSL**: Automatic Let's Encrypt certificates
- **🛡️ Security**: Rate limiting, security headers, HSTS
- **🚀 Performance**: nginx reverse proxy with caching
- **📱 Mobile**: Responsive design with PWA support
- **🔄 Auto-renewal**: SSL certificates renew automatically
- **📊 Monitoring**: Health checks and structured logging

## 🔄 Management Commands

```bash
# View logs
docker compose -f docker-compose.prod.yml logs -f

# Restart services
docker compose -f docker-compose.prod.yml restart

# Stop all services
docker compose -f docker-compose.prod.yml down

# Renew SSL certificate manually
docker compose -f docker-compose.prod.yml run --rm certbot renew

# View certificate status
docker compose -f docker-compose.prod.yml run --rm certbot certificates
```

## 🎯 SSL Certificate Auto-Renewal

Add to your server's crontab for automatic renewal:

```bash
# Edit crontab
crontab -e

# Add this line (replace /path/to/surveychat with actual path)
0 12 * * * cd /path/to/surveychat && docker compose -f docker-compose.prod.yml --env-file .env.prod run --rm certbot renew && docker compose -f docker-compose.prod.yml restart nginx
```

## 🌐 Domain Configuration

### DNS Setup
Point your domain to your server:
```
Type: A
Name: @
Value: YOUR_SERVER_IP
TTL: 300
```

### Subdomain (Optional)
For subdomain like `app.yourdomain.com`:
```
Type: A  
Name: app
Value: YOUR_SERVER_IP
TTL: 300
```

## 🔍 Troubleshooting

### SSL Certificate Issues
```bash
# Check certificate status
docker compose -f docker-compose.prod.yml logs certbot

# Test SSL configuration
docker compose -f docker-compose.prod.yml logs nginx
```

### Service Issues
```bash
# Check all services
docker compose -f docker-compose.prod.yml ps

# Check specific service logs
docker compose -f docker-compose.prod.yml logs api
docker compose -f docker-compose.prod.yml logs web-ui
```

### Google OAuth Issues
1. Verify redirect URIs in Google Console match exactly
2. Check domain is accessible via HTTPS
3. Clear browser cache and cookies

## 📊 Monitoring

The deployment includes:
- **Health checks**: `/health/live` and `/health/ready`
- **Rate limiting**: API and web UI protection
- **Security headers**: HSTS, CSP, XSS protection
- **SSL monitoring**: Certificate expiration tracking

## 🎉 Success!

After deployment:
- 🌐 **Web UI**: `https://your-domain.com`
- 🔗 **API**: `https://your-domain.com/api/v1`
- 📚 **API Docs**: `https://your-domain.com/api/v1/docs`
- 🤖 **OpenAI Compatible**: `https://your-domain.com/v1/models`

Your SurveyChat is now production-ready with enterprise-grade security! 🚀 