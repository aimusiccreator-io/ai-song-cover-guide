"""Configuration constants and style presets for AI Song Cover Guide."""

ONLINE_COVER_GENERATOR_URL = "https://aimusiccreator.io/ai-song-cover-generator"

STYLE_PROFILES = {
    "acoustic": {"bpm": 100, "vocal": "warm studio acoustic", "lufs": -14.0},
    "synthwave": {"bpm": 118, "vocal": "bright 80s chorus", "lufs": -13.0},
    "lofi": {"bpm": 78, "vocal": "soft breathy vocal", "lufs": -15.0},
    "rock": {"bpm": 132, "vocal": "energetic lead rock", "lufs": -12.0},
}


def build_workflow_info(style: str) -> dict:
    """Return workflow settings along with the hosted generator URL."""
    profile = STYLE_PROFILES.get(style, STYLE_PROFILES["acoustic"])
    return {
        "style": style,
        "endpoint": ONLINE_COVER_GENERATOR_URL,
        **profile,
    }
