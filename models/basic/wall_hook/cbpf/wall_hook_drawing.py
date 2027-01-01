"""Technical drawing for the nominal Wall Hook."""

from cbpf import Component, DrawingDimension, DrawingNote, DrawingRevision, DrawingView


def add_wall_hook_drawing(model: Component) -> None:
    """Attach the nominal drawing to the existing Wall Hook component."""
    model.with_drawing(
        name="Wall Hook Drawing",
        scale="1:1",
        gap_mm=16,
        views={
            "front": DrawingView(at=(52, 138)),
            "top": DrawingView(at=(52, 76)),
            "right": DrawingView(at=(108, 138)),
            "iso": DrawingView(
                at=(220, 142),
                scale="1:1",
                visual_style="shaded",
            ),
        },
        properties={
            "part_number": "wall-hook",
            "description": "Wall Hook technical drawing",
        },
        title_block_style="iso-7200",
        title_block={
            "title": "Wall Hook",
            "identification_number": "wall-hook",
        },
        revision=DrawingRevision(
            revision="A",
            description="Initial technical drawing",
            designer="brainboxemb",
            checker="CI",
            date="2026-11-26",
            hidden=True,
        ),
        notes=(
            DrawingNote(
                "NOTES\n"
                "1. ALL DIMENSIONS IN MM.\n"
                "2. HOLE CENTRES: 10 FROM TOP; 17 FROM BOTTOM.\n"
                "3. 2× Ø4.2 THRU; LOWER TOOL ACCESS Ø8.\n"
                "4. CHAMFERS: BODY 1.5; ENTRY 1.0; WALL RELIEF 0.3.",
                at=(14, 50),
                cap_mm=1.6,
            ),
        ),
        dimensions=(
            DrawingDimension.faces(
                "front",
                (3, 0, 0),
                (3, 0, 57),
                direction="vertical",
                offset_mm=12,
                decimals=0,
            ),
            DrawingDimension.faces(
                "top",
                (3, -7.5, 47),
                (3, 7.5, 47),
                direction="vertical",
                offset_mm=10,
                decimals=0,
            ),
            DrawingDimension.faces(
                "front",
                (0, 0, 40),
                (6, 0, 40),
                direction="horizontal",
                offset_mm=8,
                decimals=0,
            ),
            DrawingDimension.faces(
                "front",
                (6, 0, 37),
                (26, 0, 37),
                direction="horizontal",
                offset_mm=8,
                decimals=0,
            ),
            DrawingDimension.faces(
                "front",
                (16, 0, 32),
                (3, 0, 57),
                direction="vertical",
                offset_mm=8,
                decimals=0,
            ),
        ),
    )
