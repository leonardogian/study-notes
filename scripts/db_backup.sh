#!/bin/bash
# ============================================================================
# Database Backup and Restore Script
# Study notes on database operations
# ============================================================================

set -euo pipefail

# Configuration
DB_HOST="${DB_HOST:-localhost}"
DB_PORT="${DB_PORT:-5432}"
DB_NAME="${DB_NAME:-mydb}"
DB_USER="${DB_USER:-postgres}"
BACKUP_DIR="${BACKUP_DIR:-./backups}"
RETENTION_DAYS="${RETENTION_DAYS:-30}"

# Create backup directory
mkdir -p "$BACKUP_DIR"

# Timestamp for backup file
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# ============================================================================
# BACKUP FUNCTIONS
# ============================================================================

backup_postgres() {
    echo "📦 Starting PostgreSQL backup..."
    
    BACKUP_FILE="${BACKUP_DIR}/pg_${DB_NAME}_${TIMESTAMP}.sql.gz"
    
    # Dump and compress
    PGPASSWORD="$DB_PASSWORD" pg_dump \
        -h "$DB_HOST" \
        -p "$DB_PORT" \
        -U "$DB_USER" \
        -d "$DB_NAME" \
        --format=plain \
        --no-owner \
        --no-acl \
        | gzip > "$BACKUP_FILE"
    
    # Get file size
    SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
    
    echo "✅ Backup created: $BACKUP_FILE ($SIZE)"
}

backup_postgres_custom() {
    echo "📦 Creating custom format backup..."
    
    BACKUP_FILE="${BACKUP_DIR}/pg_${DB_NAME}_${TIMESTAMP}.dump"
    
    PGPASSWORD="$DB_PASSWORD" pg_dump \
        -h "$DB_HOST" \
        -p "$DB_PORT" \
        -U "$DB_USER" \
        -d "$DB_NAME" \
        --format=custom \
        --compress=9 \
        --file="$BACKUP_FILE"
    
    echo "✅ Custom backup created: $BACKUP_FILE"
}

# ============================================================================
# RESTORE FUNCTIONS
# ============================================================================

restore_postgres() {
    BACKUP_FILE="$1"
    
    if [ ! -f "$BACKUP_FILE" ]; then
        echo "❌ Backup file not found: $BACKUP_FILE"
        exit 1
    fi
    
    echo "🔄 Restoring from: $BACKUP_FILE"
    
    # Check file type
    if [[ "$BACKUP_FILE" == *.gz ]]; then
        gunzip -c "$BACKUP_FILE" | PGPASSWORD="$DB_PASSWORD" psql \
            -h "$DB_HOST" \
            -p "$DB_PORT" \
            -U "$DB_USER" \
            -d "$DB_NAME"
    elif [[ "$BACKUP_FILE" == *.dump ]]; then
        PGPASSWORD="$DB_PASSWORD" pg_restore \
            -h "$DB_HOST" \
            -p "$DB_PORT" \
            -U "$DB_USER" \
            -d "$DB_NAME" \
            --clean \
            --if-exists \
            "$BACKUP_FILE"
    else
        PGPASSWORD="$DB_PASSWORD" psql \
            -h "$DB_HOST" \
            -p "$DB_PORT" \
            -U "$DB_USER" \
            -d "$DB_NAME" \
            -f "$BACKUP_FILE"
    fi
    
    echo "✅ Restore complete"
}

# ============================================================================
# MAINTENANCE
# ============================================================================

cleanup_old_backups() {
    echo "🧹 Cleaning backups older than $RETENTION_DAYS days..."
    
    find "$BACKUP_DIR" -name "*.sql.gz" -mtime +$RETENTION_DAYS -delete
    find "$BACKUP_DIR" -name "*.dump" -mtime +$RETENTION_DAYS -delete
    
    echo "✅ Cleanup complete"
}

list_backups() {
    echo "📋 Available backups:"
    echo ""
    
    ls -lh "$BACKUP_DIR"/*.{sql.gz,dump} 2>/dev/null || echo "No backups found"
}

verify_backup() {
    BACKUP_FILE="$1"
    
    echo "🔍 Verifying backup: $BACKUP_FILE"
    
    if [[ "$BACKUP_FILE" == *.gz ]]; then
        if gunzip -t "$BACKUP_FILE" 2>/dev/null; then
            echo "✅ Backup is valid"
        else
            echo "❌ Backup is corrupted"
            exit 1
        fi
    elif [[ "$BACKUP_FILE" == *.dump ]]; then
        if pg_restore -l "$BACKUP_FILE" > /dev/null 2>&1; then
            echo "✅ Backup is valid"
        else
            echo "❌ Backup is corrupted"
            exit 1
        fi
    fi
}

# ============================================================================
# SYNC TO CLOUD
# ============================================================================

sync_to_s3() {
    S3_BUCKET="${S3_BUCKET:-my-backups}"
    
    echo "☁️ Syncing to S3: s3://$S3_BUCKET/"
    
    aws s3 sync "$BACKUP_DIR" "s3://$S3_BUCKET/database/" \
        --exclude "*" \
        --include "*.sql.gz" \
        --include "*.dump"
    
    echo "✅ Sync complete"
}

# ============================================================================
# MAIN
# ============================================================================

show_help() {
    echo "Database Backup Script"
    echo ""
    echo "Usage: $0 <command> [options]"
    echo ""
    echo "Commands:"
    echo "  backup          Create SQL backup"
    echo "  backup-custom   Create custom format backup"
    echo "  restore <file>  Restore from backup"
    echo "  list            List available backups"
    echo "  verify <file>   Verify backup integrity"
    echo "  cleanup         Remove old backups"
    echo "  sync            Sync to S3"
    echo ""
    echo "Environment variables:"
    echo "  DB_HOST         Database host (default: localhost)"
    echo "  DB_PORT         Database port (default: 5432)"
    echo "  DB_NAME         Database name"
    echo "  DB_USER         Database user"
    echo "  DB_PASSWORD     Database password"
    echo "  BACKUP_DIR      Backup directory (default: ./backups)"
    echo "  RETENTION_DAYS  Days to keep backups (default: 30)"
}

main() {
    case "${1:-help}" in
        backup)
            backup_postgres
            ;;
        backup-custom)
            backup_postgres_custom
            ;;
        restore)
            restore_postgres "${2:-}"
            ;;
        list)
            list_backups
            ;;
        verify)
            verify_backup "${2:-}"
            ;;
        cleanup)
            cleanup_old_backups
            ;;
        sync)
            sync_to_s3
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            echo "Unknown command: $1"
            show_help
            exit 1
            ;;
    esac
}

main "$@"
