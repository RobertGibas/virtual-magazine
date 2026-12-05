import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

import app.models #noqa : F401
from app.db import Base



@pytest.fixture
def session():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session