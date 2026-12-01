"""Give the service and startup tracks their own cover images."""

import sqlalchemy as sa
from alembic import op

revision = "0021_audience_track_covers"
down_revision = "0020_audience_lesson_materials"
branch_labels = None
depends_on = None

TRACKS = ("idea-validation", "mvp-launch", "first-sales")
AUDIENCE_PREFIXES = ("service", "startup")
COVER_DIR = "/media/tracks/"


def set_covers(*, distinct: bool) -> None:
    table = sa.table("tracks", sa.column("id", sa.String()), sa.column("cover_url", sa.String()))
    connection = op.get_bind()
    for prefix in AUDIENCE_PREFIXES:
        for track in TRACKS:
            track_id = f"{prefix}-{track}"
            filename = track_id if distinct else track
            connection.execute(
                table.update().where(table.c.id == track_id).values(cover_url=f"{COVER_DIR}{filename}.webp")
            )


def upgrade() -> None:
    set_covers(distinct=True)


def downgrade() -> None:
    set_covers(distinct=False)
