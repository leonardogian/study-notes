"""
Python Testing - Pytest and Best Practices
Study notes on software testing
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
from dataclasses import dataclass
from typing import List, Optional
import asyncio


# ============================================================================
# CODE TO TEST
# ============================================================================

@dataclass
class User:
    id: int
    name: str
    email: str
    is_active: bool = True


class UserRepository:
    """Database repository for users."""
    
    def __init__(self, db_connection):
        self.db = db_connection
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        result = self.db.query(f"SELECT * FROM users WHERE id = {user_id}")
        if result:
            return User(**result)
        return None
    
    def get_active_users(self) -> List[User]:
        results = self.db.query("SELECT * FROM users WHERE is_active = true")
        return [User(**r) for r in results]
    
    def create(self, user: User) -> User:
        self.db.execute(
            f"INSERT INTO users (name, email) VALUES ('{user.name}', '{user.email}')"
        )
        return user


class UserService:
    """Business logic for users."""
    
    def __init__(self, repository: UserRepository):
        self.repository = repository
    
    def get_user(self, user_id: int) -> Optional[User]:
        return self.repository.get_by_id(user_id)
    
    def validate_email(self, email: str) -> bool:
        return "@" in email and "." in email.split("@")[-1]
    
    def create_user(self, name: str, email: str) -> User:
        if not self.validate_email(email):
            raise ValueError("Invalid email format")
        
        user = User(id=0, name=name, email=email)
        return self.repository.create(user)


# ============================================================================
# BASIC TESTS
# ============================================================================

class TestUserValidation:
    """Test user validation logic."""
    
    def test_valid_email(self):
        service = UserService(Mock())
        assert service.validate_email("test@example.com") is True
    
    def test_invalid_email_no_at(self):
        service = UserService(Mock())
        assert service.validate_email("testexample.com") is False
    
    def test_invalid_email_no_domain(self):
        service = UserService(Mock())
        assert service.validate_email("test@") is False
    
    @pytest.mark.parametrize("email,expected", [
        ("user@domain.com", True),
        ("user@domain.co.uk", True),
        ("invalid", False),
        ("no@domain", False),
        ("@domain.com", True),  # Edge case
    ])
    def test_email_validation_parametrized(self, email: str, expected: bool):
        service = UserService(Mock())
        assert service.validate_email(email) is expected


# ============================================================================
# MOCKING
# ============================================================================

class TestUserService:
    """Tests with mocking."""
    
    def test_get_user_found(self):
        # Arrange
        mock_repo = Mock(spec=UserRepository)
        mock_repo.get_by_id.return_value = User(
            id=1, name="John", email="john@test.com"
        )
        service = UserService(mock_repo)
        
        # Act
        user = service.get_user(1)
        
        # Assert
        assert user is not None
        assert user.name == "John"
        mock_repo.get_by_id.assert_called_once_with(1)
    
    def test_get_user_not_found(self):
        mock_repo = Mock(spec=UserRepository)
        mock_repo.get_by_id.return_value = None
        service = UserService(mock_repo)
        
        user = service.get_user(999)
        
        assert user is None
    
    def test_create_user_success(self):
        mock_repo = Mock(spec=UserRepository)
        mock_repo.create.side_effect = lambda u: User(
            id=1, name=u.name, email=u.email
        )
        service = UserService(mock_repo)
        
        user = service.create_user("Alice", "alice@test.com")
        
        assert user.name == "Alice"
        mock_repo.create.assert_called_once()
    
    def test_create_user_invalid_email(self):
        service = UserService(Mock())
        
        with pytest.raises(ValueError, match="Invalid email"):
            service.create_user("Bob", "invalid-email")


# ============================================================================
# FIXTURES
# ============================================================================

@pytest.fixture
def mock_db():
    """Database mock fixture."""
    db = Mock()
    db.query.return_value = []
    db.execute.return_value = None
    return db


@pytest.fixture
def user_repository(mock_db):
    """Repository fixture."""
    return UserRepository(mock_db)


@pytest.fixture
def sample_users():
    """Sample users for testing."""
    return [
        User(id=1, name="Alice", email="alice@test.com"),
        User(id=2, name="Bob", email="bob@test.com"),
        User(id=3, name="Charlie", email="charlie@test.com", is_active=False),
    ]


class TestWithFixtures:
    def test_repository_with_fixtures(self, user_repository, mock_db):
        mock_db.query.return_value = {"id": 1, "name": "Test", "email": "t@t.com", "is_active": True}
        
        user = user_repository.get_by_id(1)
        
        assert user is not None
        assert user.name == "Test"


# ============================================================================
# ASYNC TESTS
# ============================================================================

async def async_fetch_user(user_id: int) -> dict:
    """Async function to test."""
    await asyncio.sleep(0.1)
    return {"id": user_id, "name": f"User {user_id}"}


@pytest.mark.asyncio
async def test_async_fetch_user():
    result = await async_fetch_user(1)
    assert result["id"] == 1
    assert "name" in result


@pytest.mark.asyncio
async def test_async_multiple():
    results = await asyncio.gather(
        async_fetch_user(1),
        async_fetch_user(2),
    )
    assert len(results) == 2


# ============================================================================
# PATCHING
# ============================================================================

class TestPatching:
    @patch("builtins.open", create=True)
    def test_file_reading(self, mock_open):
        mock_open.return_value.__enter__.return_value.read.return_value = "content"
        
        with open("test.txt") as f:
            content = f.read()
        
        assert content == "content"
    
    @patch.object(UserService, "validate_email")
    def test_with_patch_object(self, mock_validate):
        mock_validate.return_value = True
        service = UserService(Mock())
        
        # validate_email always returns True now
        assert service.validate_email("anything") is True


# ============================================================================
# MARKERS
# ============================================================================

@pytest.mark.slow
def test_slow_operation():
    """Mark as slow test."""
    import time
    time.sleep(0.5)
    assert True


@pytest.mark.skip(reason="Not implemented yet")
def test_future_feature():
    pass


@pytest.mark.skipif(
    condition=True,  # Some runtime condition
    reason="Skipping on this platform"
)
def test_platform_specific():
    pass


# Run with: pytest -v -m "not slow"
