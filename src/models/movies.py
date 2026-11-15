import datetime
import decimal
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
    Column, Integer,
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


class MovieStatusEnum(str, Enum):
    RELEASED = "Released"
    POST_PRODUCTION = "Post Production"
    IN_PRODUCTION = "In Production"


class MoviesModel(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    date: Mapped[datetime.datetime] = mapped_column(Date, nullable=False)
    score: Mapped[float] = mapped_column(Float, nullable=False)
    imdb: Mapped[float] = mapped_column(Float, nullable=False)
    votes: Mapped[int] = mapped_column(Integer, nullable=False)
    mate_score: Mapped[Optional[float]] = mapped_column(Float)
    overview: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    budget: Mapped[float] = mapped_column(DECIMAL(15, 2), nullable=False)
    revenue: Mapped[float] = mapped_column(Float, nullable=False)
