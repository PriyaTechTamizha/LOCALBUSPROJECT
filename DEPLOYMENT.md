# Deployment Guide

## Production Deployment

### Pre-Deployment Checklist

- [ ] Code reviewed and tested
- [ ] Database backed up
- [ ] Environment variables configured
- [ ] SSL certificates obtained
- [ ] Performance testing completed
- [ ] Security audit passed
- [ ] Monitoring tools configured
- [ ] Rollback plan prepared

---

## Server Setup

### System Requirements

- **OS**: Ubuntu 20.04 LTS or CentOS 8
- **RAM**: 8GB minimum, 16GB recommended
- **CPU**: 4 cores minimum
- **Disk**: 50GB SSD minimum
- **Database**: MySQL 8.0+
- **Python**: 3.8+

### Install Dependencies

```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install -y python3.8 python3-pip mysql-server nginx certbot

# CentOS
sudo yum install -y python38 python38-pip mysql-server nginx certbot
```

---

## Application Deployment

### 1. Copy Project Files

```bash
# Create application directory
sudo mkdir -p /var/www/bus-crowd-prediction
sudo chown $USER:$USER /var/www/bus-crowd-prediction

# Copy project files
cp -r /path/to/LACAL_BUS_CROWD_PREDECTION/* /var/www/bus-crowd-prediction/
```

### 2. Set Up Virtual Environment

```bash
cd /var/www/bus-crowd-prediction

# Create virtual environment
python3 -m venv venv

# Activate environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Create .env file
cat > .env << EOF
DB_HOST=localhost
DB_USER=bus_app
DB_PASSWORD=secure_password_here
DB_NAME=bus_crowd_prediction

API_DEBUG=False
API_PORT=5000
API_HOST=0.0.0.0

MODEL_PATH=models/random_forest.joblib
SCALER_PATH=models/scaler.joblib

FLASK_ENV=production
EOF

# Set secure permissions
chmod 600 .env
```

### 4. Run with Gunicorn

```bash
# Install Gunicorn
pip install gunicorn

# Run application
gunicorn -w 4 -b 0.0.0.0:5000 main:app
```

### 5. Create Systemd Service

```bash
# Create service file
sudo nano /etc/systemd/system/bus-crowd-api.service
```

```ini
[Unit]
Description=Bus Crowd Prediction API
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/var/www/bus-crowd-prediction
Environment="PATH=/var/www/bus-crowd-prediction/venv/bin"
ExecStart=/var/www/bus-crowd-prediction/venv/bin/gunicorn \
    -w 4 -b 0.0.0.0:5000 \
    --timeout 60 \
    --access-logfile /var/log/bus-crowd/access.log \
    --error-logfile /var/log/bus-crowd/error.log \
    main:app
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable bus-crowd-api
sudo systemctl start bus-crowd-api

# Check status
sudo systemctl status bus-crowd-api
```

---

## Database Deployment

### 1. Create Database User

```bash
# Connect to MySQL
mysql -u root -p

# Create user and grant privileges
CREATE USER 'bus_app'@'localhost' IDENTIFIED BY 'secure_password_here';
GRANT ALL PRIVILEGES ON bus_crowd_prediction.* TO 'bus_app'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 2. Create Database and Tables

```bash
# Load schema
mysql -u root -p < database/schema.sql

# Load sample data (optional)
mysql -u root -p bus_crowd_prediction < database/sample_data.sql
```

### 3. Database Backup

```bash
# Automated backup script
sudo nano /usr/local/bin/backup-bus-db.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/backups/bus-crowd-db"
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$BACKUP_DIR/bus_crowd_$DATE.sql.gz"

mkdir -p $BACKUP_DIR

mysqldump -u bus_app -p${DB_PASSWORD} bus_crowd_prediction | gzip > $BACKUP_FILE

# Keep last 30 days
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete

echo "Backup completed: $BACKUP_FILE"
```

```bash
# Make executable and schedule with cron
chmod +x /usr/local/bin/backup-bus-db.sh

# Add to crontab (daily at 2 AM)
sudo crontab -e
# Add: 0 2 * * * /usr/local/bin/backup-bus-db.sh
```

---

## Web Server Configuration

### Nginx Reverse Proxy

```bash
# Create Nginx config
sudo nano /etc/nginx/sites-available/bus-crowd
```

```nginx
upstream bus_app {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    # SSL certificates
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Client body size limit
    client_max_body_size 50M;

    # Gzip compression
    gzip on;
    gzip_types text/plain text/css text/xml text/javascript 
               application/x-javascript application/xml+rss;

    # Frontend
    location / {
        root /var/www/bus-crowd-prediction/frontend;
        try_files $uri $uri/ /index.html;
    }

    # API proxy
    location /api/ {
        proxy_pass http://bus_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;

        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # Static files caching
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # Deny access to hidden files
    location ~ /\. {
        deny all;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/bus-crowd /etc/nginx/sites-enabled/

# Test configuration
sudo nginx -t

# Reload Nginx
sudo systemctl reload nginx
```

### SSL Certificate Setup

```bash
# Install Let's Encrypt
sudo apt-get install -y certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --standalone -d yourdomain.com -d www.yourdomain.com

# Auto-renew
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

---

## Monitoring & Logging

### Application Logging

```bash
# Create log directory
sudo mkdir -p /var/log/bus-crowd
sudo chown www-data:www-data /var/log/bus-crowd

# Configure log rotation
sudo nano /etc/logrotate.d/bus-crowd
```

```
/var/log/bus-crowd/*.log {
    daily
    rotate 14
    missingok
    compress
    delaycompress
    notifempty
    create 0640 www-data www-data
}
```

### Performance Monitoring

```bash
# Install monitoring tools
sudo apt-get install -y htop iotop nethogs

# Monitor application
watch -n 1 'ps aux | grep gunicorn'

# Check logs
tail -f /var/log/bus-crowd/error.log
tail -f /var/log/bus-crowd/access.log
```

### Health Check Script

```bash
#!/bin/bash
# /usr/local/bin/health-check.sh

HEALTH_URL="https://yourdomain.com/api/health"
EMAIL="admin@example.com"

response=$(curl -s -o /dev/null -w "%{http_code}" $HEALTH_URL)

if [ $response -ne 200 ]; then
    echo "Health check failed: $response" | mail -s "Bus Crowd API Down" $EMAIL
    # Restart service
    sudo systemctl restart bus-crowd-api
fi
```

```bash
# Schedule health check
(crontab -l 2>/dev/null; echo "*/5 * * * * /usr/local/bin/health-check.sh") | crontab -
```

---

## Security Hardening

### Firewall Configuration

```bash
# Enable UFW firewall
sudo ufw enable

# Allow SSH
sudo ufw allow 22/tcp

# Allow HTTP/HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Deny all other traffic
sudo ufw default deny incoming
sudo ufw default allow outgoing
```

### Database Security

```bash
# Restrict MySQL access
sudo mysql -u root -p
mysql> UPDATE mysql.user SET Host='localhost' WHERE Host='%';
mysql> FLUSH PRIVILEGES;
mysql> EXIT;
```

### Application Security

```bash
# Set proper file permissions
sudo chown -R www-data:www-data /var/www/bus-crowd-prediction
sudo chmod -R 755 /var/www/bus-crowd-prediction/frontend
sudo chmod -R 750 /var/www/bus-crowd-prediction/src
```

---

## Load Balancing (Optional)

### Multiple Application Instances

```nginx
upstream bus_cluster {
    server 127.0.0.1:5001;
    server 127.0.0.1:5002;
    server 127.0.0.1:5003;
    server 127.0.0.1:5004;
}

server {
    listen 443 ssl http2;
    
    location /api/ {
        proxy_pass http://bus_cluster;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Docker Deployment

```dockerfile
# Dockerfile
FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "main:app"]
```

```bash
# Build image
docker build -t bus-crowd-api:1.0 .

# Run container
docker run -d -p 5000:5000 -e DB_HOST=db bus-crowd-api:1.0

# Docker Compose
# version: '3.8'
# services:
#   api:
#     build: .
#     ports:
#       - "5000:5000"
#     environment:
#       - DB_HOST=mysql
#   mysql:
#     image: mysql:8.0
#     environment:
#       - MYSQL_ROOT_PASSWORD=root_password
```

---

## Troubleshooting

### Check Service Status

```bash
sudo systemctl status bus-crowd-api

# View recent logs
sudo journalctl -u bus-crowd-api -n 50 --no-pager

# Restart service
sudo systemctl restart bus-crowd-api
```

### Database Connection Issues

```bash
# Test connection
mysql -u bus_app -p -h localhost bus_crowd_prediction -e "SELECT 1;"

# Check MySQL status
sudo systemctl status mysql
```

### High Memory Usage

```bash
# Check processes
ps aux | sort -nrk 4,4 | head -n 10

# Increase swap
sudo dd if=/dev/zero of=/swapfile bs=1G count=4
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

---

## Rollback Procedure

```bash
# Keep deployment backups
tar -czf bus-crowd-backup-$(date +%Y%m%d).tar.gz /var/www/bus-crowd-prediction

# Rollback if needed
sudo systemctl stop bus-crowd-api
tar -xzf bus-crowd-backup-YYYYMMDD.tar.gz
sudo systemctl start bus-crowd-api
```

---

## Performance Tuning

### Database Optimization

```sql
-- Add indexes for frequently accessed columns
CREATE INDEX idx_crowd_route_hour ON crowd_data(route_id, hour);
CREATE INDEX idx_prediction_date ON predictions(prediction_date);

-- Enable query cache
SET GLOBAL query_cache_type = ON;
SET GLOBAL query_cache_size = 268435456;
```

### Application Tuning

```bash
# Increase Gunicorn workers
gunicorn -w 8 -b 0.0.0.0:5000 main:app

# Add caching
pip install flask-caching redis

# Configure Redis
sudo apt-get install redis-server
sudo systemctl start redis-server
```

---

## Support & Maintenance

### Regular Tasks

- **Daily**: Check logs, monitor performance
- **Weekly**: Verify backups, security patches
- **Monthly**: Full system backup, performance review
- **Quarterly**: Security audit, dependency updates

### Contact & Support

- Issues: GitHub Issues or issue tracker
- Documentation: See README.md, ARCHITECTURE.md
- API Docs: See API_REFERENCE.md
