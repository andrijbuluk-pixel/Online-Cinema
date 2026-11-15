import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import (
    String,
    Float,
    Text,
    DECIMAL,
    UniqueConstraint,
    Date,
    ForeignKey,
    Table,
    Column,
)
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Enum as SQLAlchemyEnum

from src.models.base import Base


MovieGenresModel = Table(
    "movie_genres",
    Base.metadata,
    Column(
        "movie_id",
        ForeignKey("movies_id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    ),

    Column(
        "genres_id",
        ForeignKey("genres_id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    )
)

MovieDirectorsModel = Table(
    "movie_directors",
    Base.metadata,
    Column(
        "movie_id",
        ForeignKey("movies_id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    ),

    Column(
        "director_id",
        ForeignKey("directors_id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    )
)
ActorsMoviesModel = Table(
    "actors_movies",
    Base.metadata,
    Column(
        "movie_id",
        ForeignKey("movies.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        "actor_id",
        ForeignKey("actors.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
)

MoviesLanguagesModel = Table(
    "movies_languages",
    Base.metadata,
    Column(
        "movie_id",
        ForeignKey("movies.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        "language_id",
        ForeignKey("languages.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
)

