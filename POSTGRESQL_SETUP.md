# PostgreSQL Production Setup Guide

This guide explains how to configure PostgreSQL for production scaling to support 10,000+ users and handle high-performance meal plan generation.

## Quick Setup

### 1. Set Database URL
```bash
export DATABASE_URL="postgresql://username:password@host:port/database_name"
```

### 2. Run Setup Script
```bash
python scripts/setup_postgresql.py
```

### 3. Deploy with PostgreSQL
Your application will automatically use PostgreSQL in production when `DATABASE_URL` is set.

## Detailed Configuration

### Environment Variables

#### Required
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Secure random key for production

#### Optional Database Tuning
- `DB_POOL_SIZE`: Connection pool size (default: 20)
- `DB_MAX_OVERFLOW`: Max overflow connections (default: 30) 
- `DB_POOL_RECYCLE`: Connection recycle time in seconds (default: 1800)
- `DB_POOL_TIMEOUT`: Pool timeout in seconds (default: 30)
- `DB_CONNECT_TIMEOUT`: Connection timeout in seconds (default: 30)
- `DB_SSL_MODE`: SSL mode (default: prefer)

#### Redis Caching (Recommended)
- `REDIS_URL`: Redis connection string for caching

### Platform-Specific Setup

#### Railway
1. Add PostgreSQL plugin in Railway dashboard
2. Set environment variables:
```bash
# Railway automatically provides DATABASE_URL
SECRET_KEY=your-secure-key
REDIS_URL=your-redis-url  # Add Redis plugin
```

#### Render
1. Create PostgreSQL database service
2. Set environment variables in web service:
```bash
DATABASE_URL=postgresql://...  # From PostgreSQL service
SECRET_KEY=your-secure-key
REDIS_URL=redis://...  # From Redis service
```

#### Heroku
1. Add PostgreSQL addon:
```bash
heroku addons:create heroku-postgresql:mini
heroku addons:create heroku-redis:mini
```

2. Configure app:
```bash
heroku config:set SECRET_KEY=your-secure-key
```

#### Docker
Use the provided `docker-compose.yml`:
```bash
docker-compose up --build
```

## Performance Configuration

### Connection Pool Settings
- **Pool Size**: 20 connections (can handle ~200 concurrent users)
- **Max Overflow**: 30 additional connections for spikes
- **Pool Recycle**: Connections recycled every 30 minutes
- **Pre-ping**: Validates connections before use

### PostgreSQL Settings Applied
- `shared_buffers`: 256MB for query caching
- `effective_cache_size`: 1GB for query planning
- `work_mem`: 4MB per query operation
- `maintenance_work_mem`: 64MB for maintenance operations
- `checkpoint_completion_target`: 0.9 for smooth checkpoints
- `wal_buffers`: 16MB for write-ahead logging

### Performance Indexes Created
- **GIN indexes** on JSON columns for fast meal plan searches
- **Partial indexes** for active users and public meal plans
- **Covering indexes** for common authentication and analytics queries
- **Composite indexes** for complex filtering operations

## Monitoring and Maintenance

### Query Performance Monitoring
The setup enables:
- `pg_stat_statements` extension for query analysis
- Slow query logging (>1 second)
- Connection and session tracking

### Maintenance Scripts
```bash
# Optimize database performance
python scripts/optimize_database.py

# Check database stats via API (premium users)
curl -X GET /api/database/stats

# Clear cache if needed
curl -X POST /api/cache/clear
```

### Health Checks
The application provides health endpoints:
- `/api/health` - Overall system health including database
- `/api/metrics` - Performance metrics including cache hit rates

## Scaling Guidelines

### For 1,000 Users
- **Database**: 2 CPU, 4GB RAM, 100GB storage
- **Connection Pool**: Default settings (20 + 30 overflow)
- **Cache**: 512MB Redis instance

### For 10,000 Users  
- **Database**: 4 CPU, 8GB RAM, 500GB storage
- **Connection Pool**: Increase to 40 + 60 overflow
- **Cache**: 2GB Redis instance
- **Read Replicas**: Consider for analytics queries

### For 100,000+ Users
- **Database**: 8+ CPU, 16+ GB RAM, 1TB+ storage
- **Connection Pool**: 60 + 90 overflow, multiple app instances
- **Cache**: 4GB+ Redis instance
- **Read Replicas**: Multiple replicas for read-heavy workloads
- **Sharding**: Consider horizontal partitioning by user regions

## Migration from SQLite

### Automatic Migration
The setup script can automatically migrate data:
```bash
python scripts/setup_postgresql.py
# Follow prompts to migrate from existing SQLite database
```

### Manual Migration Steps
1. **Export SQLite data**:
```bash
sqlite3 instance/cibozer.db .dump > sqlite_backup.sql
```

2. **Clean and import to PostgreSQL**:
```bash
# Edit sqlite_backup.sql to remove SQLite-specific syntax
psql $DATABASE_URL < cleaned_backup.sql
```

3. **Verify migration**:
```bash
python scripts/setup_postgresql.py  # Runs validation
```

## Security Configuration

### SSL/TLS
- Set `DB_SSL_MODE=require` for production
- Use `sslmode=require` in DATABASE_URL if needed

### Network Security
- Whitelist application server IPs
- Use private networks when possible
- Enable connection encryption

### Access Control
- Create dedicated database user for application
- Grant minimal required permissions
- Use strong passwords and rotate regularly

## Troubleshooting

### Connection Issues
```bash
# Test direct connection
psql $DATABASE_URL

# Check connection from application
python -c "from app import create_app; app=create_app(); app.app_context().push(); from app.extensions import db; print(db.engine.execute('SELECT 1'))"
```

### Performance Issues
```bash
# Check slow queries
psql $DATABASE_URL -c "SELECT query, mean_time, calls FROM pg_stat_statements ORDER BY mean_time DESC LIMIT 10;"

# Analyze table sizes
psql $DATABASE_URL -c "SELECT schemaname,tablename,pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size FROM pg_tables WHERE schemaname='public' ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;"
```

### Cache Issues
```bash
# Clear application cache
curl -X POST /api/cache/clear

# Check cache stats  
curl -X GET /api/cache/stats
```

## Environment Variables Reference

### Production Environment Variables
```bash
# Required
DATABASE_URL=postgresql://user:pass@host:port/db
SECRET_KEY=your-secure-secret-key

# Optional Performance Tuning
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=30  
DB_POOL_RECYCLE=1800
DB_POOL_TIMEOUT=30
DB_CONNECT_TIMEOUT=30
DB_SSL_MODE=prefer

# Caching (Highly Recommended)
REDIS_URL=redis://host:port/0
CACHE_DEFAULT_TIMEOUT=3600

# Security
SESSION_COOKIE_SECURE=true
SESSION_COOKIE_HTTPONLY=true
SESSION_COOKIE_SAMESITE=Strict

# Monitoring
LOG_TO_STDOUT=true
LOG_LEVEL=INFO

# Payment Processing
STRIPE_SECRET_KEY=sk_...
STRIPE_PUBLISHABLE_KEY=pk_...
STRIPE_WEBHOOK_SECRET=whsec_...

# Email
MAIL_SERVER=smtp.gmail.com
MAIL_USERNAME=your-email
MAIL_PASSWORD=your-app-password
```

## Performance Benchmarks

### Expected Performance with PostgreSQL
- **Meal Plan Generation**: <3 seconds (with Redis cache: <500ms for cached plans)
- **User Authentication**: <100ms
- **Database Queries**: <50ms average
- **Concurrent Users**: 500+ with default pool settings
- **Cache Hit Rate**: >80% for meal templates

### Monitoring Targets
- **Response Time**: <200ms for 95% of requests
- **Database CPU**: <70% average usage
- **Connection Pool**: <80% utilization
- **Cache Hit Rate**: >75% for optimal performance

This setup provides a solid foundation for scaling Cibozer to 10,000+ users while maintaining fast response times and reliable performance.