#!/bin/bash
# ============================================================================
# Development Environment Setup Script
# Study notes on shell scripting and automation
# ============================================================================

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
    exit 1
}

# ============================================================================
# SYSTEM CHECK
# ============================================================================

check_requirements() {
    log_info "Checking system requirements..."
    
    # Check Python
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        log_success "Python $PYTHON_VERSION found"
    else
        log_error "Python 3 is not installed"
    fi
    
    # Check pip
    if command -v pip3 &> /dev/null; then
        log_success "pip3 found"
    else
        log_warning "pip3 not found, installing..."
        sudo apt-get install -y python3-pip
    fi
    
    # Check Docker
    if command -v docker &> /dev/null; then
        DOCKER_VERSION=$(docker --version | cut -d' ' -f3 | tr -d ',')
        log_success "Docker $DOCKER_VERSION found"
    else
        log_warning "Docker not installed"
    fi
    
    # Check Git
    if command -v git &> /dev/null; then
        GIT_VERSION=$(git --version | cut -d' ' -f3)
        log_success "Git $GIT_VERSION found"
    else
        log_error "Git is not installed"
    fi
}

# ============================================================================
# PYTHON ENVIRONMENT
# ============================================================================

setup_python_env() {
    log_info "Setting up Python virtual environment..."
    
    VENV_DIR="${1:-.venv}"
    
    # Create venv if doesn't exist
    if [ ! -d "$VENV_DIR" ]; then
        python3 -m venv "$VENV_DIR"
        log_success "Created virtual environment: $VENV_DIR"
    else
        log_info "Virtual environment already exists"
    fi
    
    # Activate venv
    source "$VENV_DIR/bin/activate"
    
    # Upgrade pip
    pip install --upgrade pip
    
    # Install dependencies if requirements.txt exists
    if [ -f "requirements.txt" ]; then
        log_info "Installing dependencies from requirements.txt..."
        pip install -r requirements.txt
        log_success "Dependencies installed"
    fi
    
    # Install dev dependencies if exists
    if [ -f "requirements-dev.txt" ]; then
        log_info "Installing dev dependencies..."
        pip install -r requirements-dev.txt
    fi
}

# ============================================================================
# DATABASE SETUP
# ============================================================================

setup_database() {
    log_info "Setting up database..."
    
    DB_NAME="${DB_NAME:-study_db}"
    DB_USER="${DB_USER:-postgres}"
    DB_HOST="${DB_HOST:-localhost}"
    DB_PORT="${DB_PORT:-5432}"
    
    # Check if PostgreSQL is running
    if command -v pg_isready &> /dev/null; then
        if pg_isready -h "$DB_HOST" -p "$DB_PORT" &> /dev/null; then
            log_success "PostgreSQL is running"
        else
            log_warning "PostgreSQL is not running"
        fi
    fi
    
    # Run migrations if alembic is available
    if command -v alembic &> /dev/null; then
        log_info "Running database migrations..."
        alembic upgrade head
        log_success "Migrations applied"
    fi
}

# ============================================================================
# DOCKER SETUP
# ============================================================================

setup_docker() {
    log_info "Setting up Docker containers..."
    
    if [ -f "docker-compose.yaml" ] || [ -f "docker-compose.yml" ]; then
        # Pull latest images
        docker-compose pull
        
        # Build containers
        docker-compose build
        
        # Start containers
        docker-compose up -d
        
        log_success "Docker containers started"
        
        # Show container status
        docker-compose ps
    else
        log_warning "docker-compose.yaml not found"
    fi
}

# ============================================================================
# GIT HOOKS
# ============================================================================

setup_git_hooks() {
    log_info "Setting up Git hooks..."
    
    HOOKS_DIR=".git/hooks"
    
    if [ ! -d "$HOOKS_DIR" ]; then
        log_error "Not a git repository"
    fi
    
    # Pre-commit hook
    cat > "$HOOKS_DIR/pre-commit" << 'EOF'
#!/bin/bash
set -e

echo "Running pre-commit checks..."

# Format with black
if command -v black &> /dev/null; then
    black --check .
fi

# Lint with ruff
if command -v ruff &> /dev/null; then
    ruff check .
fi

# Type check
if command -v mypy &> /dev/null; then
    mypy . --ignore-missing-imports
fi

echo "Pre-commit checks passed!"
EOF
    
    chmod +x "$HOOKS_DIR/pre-commit"
    log_success "Git hooks installed"
}

# ============================================================================
# CLEANUP
# ============================================================================

cleanup() {
    log_info "Cleaning up..."
    
    # Remove Python cache
    find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    find . -type f -name "*.pyc" -delete 2>/dev/null || true
    
    # Remove pytest cache
    find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
    
    # Remove mypy cache
    find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
    
    log_success "Cleanup complete"
}

# ============================================================================
# MAIN
# ============================================================================

show_help() {
    echo "Usage: $0 [command]"
    echo ""
    echo "Commands:"
    echo "  check      Check system requirements"
    echo "  python     Setup Python environment"
    echo "  db         Setup database"
    echo "  docker     Setup Docker containers"
    echo "  hooks      Setup Git hooks"
    echo "  cleanup    Clean cache files"
    echo "  all        Run all setup steps"
    echo "  help       Show this help"
}

main() {
    case "${1:-all}" in
        check)
            check_requirements
            ;;
        python)
            setup_python_env
            ;;
        db)
            setup_database
            ;;
        docker)
            setup_docker
            ;;
        hooks)
            setup_git_hooks
            ;;
        cleanup)
            cleanup
            ;;
        all)
            check_requirements
            setup_python_env
            setup_git_hooks
            cleanup
            log_success "Setup complete!"
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            log_error "Unknown command: $1"
            ;;
    esac
}

main "$@"
