

# SQLAlchemy configuration for database connection and session management
import os
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database connection URL (PostgreSQL) from environment variable
DATABASE_URL = os.getenv("DATABASE_URL")

# Create SQLAlchemy engine for database connection
engine = create_engine(DATABASE_URL)

# Create a configured "Session" class for database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


