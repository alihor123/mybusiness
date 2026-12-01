"""Attach NotebookLM lesson videos to service and startup tracks."""

import json
from pathlib import Path

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB

revision = "0022_audience_lesson_videos"
down_revision = "0021_audience_track_covers"
branch_labels = None
depends_on = None

SEED = Path(__file__).resolve().parents[1] / "seed_data" / "tracks_by_audience.json"

VIDEO_STEPS = {
    "service-idea-validation-02": "/media/tracks/idea-validation.webp",
    "service-mvp-launch-02": "/media/tracks/mvp-launch.webp",
    "service-first-sales-02": "/media/tracks/first-sales.webp",
    "startup-idea-validation-02": "/media/tracks/idea-validation.webp",
    "startup-mvp-launch-02": "/media/tracks/mvp-launch.webp",
    "startup-first-sales-02": "/media/tracks/first-sales.webp",
}


def update_step_videos(*, use_real_videos: bool) -> None:
    tracks = json.loads(SEED.read_text(encoding="utf-8"))["tracks"]
    steps = {step["id"]: step for track in tracks for step in track["steps"]}
    table = sa.table(
        "learning_steps",
        sa.column("id", sa.String()),
        sa.column("blocks", JSONB()),
    )
    connection = op.get_bind()
    for step_id, old_poster in VIDEO_STEPS.items():
        blocks = json.loads(json.dumps(steps[step_id]["blocks"]))
        if not use_real_videos:
            for block in blocks:
                if block.get("type") == "video":
                    block["url"] = "/media/lessons/demo.mp4"
                    block["poster_url"] = old_poster
        connection.execute(table.update().where(table.c.id == step_id).values(blocks=blocks))


def upgrade() -> None:
    update_step_videos(use_real_videos=True)


def downgrade() -> None:
    update_step_videos(use_real_videos=False)
