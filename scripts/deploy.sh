#!/bin/bash
# ============================================================================
# Docker Deployment Script
# Study notes on container orchestration
# ============================================================================

set -euo pipefail

# Configuration
PROJECT_NAME="${PROJECT_NAME:-myapp}"
REGISTRY="${DOCKER_REGISTRY:-ghcr.io}"
IMAGE_NAME="${REGISTRY}/${PROJECT_NAME}"
ENVIRONMENT="${ENVIRONMENT:-development}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log() { echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1"; }
success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
error() { echo -e "${RED}[ERROR]${NC} $1"; exit 1; }
warning() { echo -e "${YELLOW}[WARNING]${NC} $1"; }

# ============================================================================
# BUILD
# ============================================================================

build_image() {
    local TAG="${1:-latest}"
    
    log "Building Docker image: ${IMAGE_NAME}:${TAG}"
    
    docker build \
        --tag "${IMAGE_NAME}:${TAG}" \
        --tag "${IMAGE_NAME}:latest" \
        --build-arg BUILD_DATE="$(date -u +'%Y-%m-%dT%H:%M:%SZ')" \
        --build-arg VERSION="${TAG}" \
        --file Dockerfile \
        .
    
    success "Image built: ${IMAGE_NAME}:${TAG}"
}

build_multi_platform() {
    local TAG="${1:-latest}"
    
    log "Building multi-platform image..."
    
    docker buildx build \
        --platform linux/amd64,linux/arm64 \
        --tag "${IMAGE_NAME}:${TAG}" \
        --push \
        .
    
    success "Multi-platform image pushed"
}

# ============================================================================
# PUSH
# ============================================================================

push_image() {
    local TAG="${1:-latest}"
    
    log "Pushing image to registry..."
    
    # Login to registry
    if [ -n "${DOCKER_PASSWORD:-}" ]; then
        echo "$DOCKER_PASSWORD" | docker login "$REGISTRY" -u "$DOCKER_USERNAME" --password-stdin
    fi
    
    docker push "${IMAGE_NAME}:${TAG}"
    docker push "${IMAGE_NAME}:latest"
    
    success "Image pushed: ${IMAGE_NAME}:${TAG}"
}

# ============================================================================
# DEPLOY
# ============================================================================

deploy_local() {
    log "Deploying locally with docker-compose..."
    
    docker-compose -f docker-compose.yaml up -d
    
    success "Local deployment complete"
    docker-compose ps
}

deploy_production() {
    log "Deploying to production..."
    
    # Pull latest image
    docker pull "${IMAGE_NAME}:latest"
    
    # Blue-green deployment
    local NEW_CONTAINER="${PROJECT_NAME}_new"
    local OLD_CONTAINER="${PROJECT_NAME}"
    
    # Start new container
    docker run -d \
        --name "$NEW_CONTAINER" \
        --env-file .env.production \
        --network app-network \
        --restart unless-stopped \
        "${IMAGE_NAME}:latest"
    
    # Wait for health check
    log "Waiting for health check..."
    sleep 10
    
    if docker exec "$NEW_CONTAINER" curl -f http://localhost:8000/health &>/dev/null; then
        # Stop old container
        docker stop "$OLD_CONTAINER" 2>/dev/null || true
        docker rm "$OLD_CONTAINER" 2>/dev/null || true
        
        # Rename new container
        docker rename "$NEW_CONTAINER" "$OLD_CONTAINER"
        
        success "Production deployment complete"
    else
        error "Health check failed, rolling back..."
        docker stop "$NEW_CONTAINER"
        docker rm "$NEW_CONTAINER"
    fi
}

rollback() {
    local PREVIOUS_TAG="${1:-}"
    
    if [ -z "$PREVIOUS_TAG" ]; then
        # Get previous tag from history
        PREVIOUS_TAG=$(docker images --format "{{.Tag}}" "${IMAGE_NAME}" | head -2 | tail -1)
    fi
    
    log "Rolling back to: ${IMAGE_NAME}:${PREVIOUS_TAG}"
    
    docker pull "${IMAGE_NAME}:${PREVIOUS_TAG}"
    
    docker stop "${PROJECT_NAME}" 2>/dev/null || true
    docker rm "${PROJECT_NAME}" 2>/dev/null || true
    
    docker run -d \
        --name "${PROJECT_NAME}" \
        --env-file .env.production \
        --network app-network \
        --restart unless-stopped \
        "${IMAGE_NAME}:${PREVIOUS_TAG}"
    
    success "Rollback complete"
}

# ============================================================================
# UTILITIES
# ============================================================================

logs() {
    docker logs -f "${PROJECT_NAME}"
}

shell() {
    docker exec -it "${PROJECT_NAME}" /bin/bash
}

status() {
    echo "🐳 Container Status:"
    docker ps -a --filter "name=${PROJECT_NAME}"
    
    echo ""
    echo "📊 Resource Usage:"
    docker stats --no-stream "${PROJECT_NAME}" 2>/dev/null || true
}

cleanup() {
    log "Cleaning up Docker resources..."
    
    # Remove stopped containers
    docker container prune -f
    
    # Remove unused images
    docker image prune -f
    
    # Remove unused networks
    docker network prune -f
    
    # Remove unused volumes (careful!)
    # docker volume prune -f
    
    success "Cleanup complete"
    
    echo ""
    echo "Disk usage:"
    docker system df
}

# ============================================================================
# MAIN
# ============================================================================

show_help() {
    cat << EOF
Docker Deployment Script

Usage: $0 <command> [options]

Commands:
  build [tag]       Build Docker image
  build-multi [tag] Build multi-platform image
  push [tag]        Push image to registry
  deploy-local      Deploy with docker-compose
  deploy-prod       Deploy to production
  rollback [tag]    Rollback to previous version
  logs              Follow container logs
  shell             Open shell in container
  status            Show container status
  cleanup           Clean Docker resources
  
Environment:
  DOCKER_REGISTRY   Container registry URL
  PROJECT_NAME      Project name
  ENVIRONMENT       Deployment environment
  
Examples:
  $0 build v1.0.0
  $0 deploy-prod
  $0 rollback v0.9.0
EOF
}

main() {
    case "${1:-help}" in
        build)       build_image "${2:-latest}" ;;
        build-multi) build_multi_platform "${2:-latest}" ;;
        push)        push_image "${2:-latest}" ;;
        deploy-local) deploy_local ;;
        deploy-prod) deploy_production ;;
        rollback)    rollback "${2:-}" ;;
        logs)        logs ;;
        shell)       shell ;;
        status)      status ;;
        cleanup)     cleanup ;;
        help|--help|-h) show_help ;;
        *) error "Unknown command: $1" ;;
    esac
}

main "$@"
