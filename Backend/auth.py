# auth.py - Simplified version without JWT tokens
from fastapi import Depends, HTTPException, status
from database import get_database

def get_db():
    """Database dependency."""
    return get_database()