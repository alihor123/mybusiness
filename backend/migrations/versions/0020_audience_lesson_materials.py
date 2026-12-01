"""Refresh audience lesson visuals and practical exercises."""

import json
from pathlib import Path

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB

revision = "0020_audience_lesson_materials"
down_revision = "0019_audience_routes"
branch_labels = None
depends_on = None

SEED = Path(__file__).resolve().parents[1] / "seed_data"


def apply_steps(rows: dict) -> None:
    table = sa.table(
        "learning_steps",
        sa.column("id", sa.String()),
        sa.column("blocks", JSONB()),
        sa.column("prompt", sa.Text()),
        sa.column("criteria", JSONB()),
        sa.column("options", JSONB()),
        sa.column("title", sa.String()),
    )
    bind = op.get_bind()
    for step_id, values in rows.items():
        bind.execute(table.update().where(table.c.id == step_id).values(**values))


def previous_steps() -> dict:
    return json.loads((SEED / "audience_steps_before_0020.json").read_text(encoding="utf-8"))


def upgrade() -> None:
    tracks = json.loads((SEED / "tracks_by_audience.json").read_text(encoding="utf-8"))["tracks"]
    steps = {step["id"]: step for track in tracks for step in track["steps"]}
    apply_steps({
        step_id: {field: steps[step_id][field] for field in values}
        for step_id, values in previous_steps().items()
    })


def downgrade() -> None:
    apply_steps(previous_steps())
