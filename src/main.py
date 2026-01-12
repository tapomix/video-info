#!/usr/bin/env python3
"""
Video Info - Extract track information from video files
"""

import sys
import json
from pathlib import Path
from pymediainfo import MediaInfo

# ANSI colors
GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"

# Symbols
CHECK = f"{GREEN}[YES]{RESET}"
CROSS = f"{RED}[NO]{RESET}"


def get_language(track) -> str:
    """Extract track language."""
    lang = track.language
    if lang:
        return lang
    if hasattr(track, "other_language") and track.other_language:
        return (
            track.other_language[0]
            if isinstance(track.other_language, list)
            else track.other_language
        )
    return "und"


def get_bool_attr(track, attr: str) -> bool:
    """Check if a track attribute is truthy (handles string/bool values)."""
    value = getattr(track, attr, None)
    if value is None:
        return False
    if isinstance(value, str):
        return value.lower() in ("yes", "true", "1")
    return bool(value)


def get_codec(track) -> str:
    """Extract track codec."""
    codec = (
        getattr(track, "codec_id", None)
        or getattr(track, "format", None)
        or getattr(track, "commercial_name", None)
        or "unknown"
    )
    return codec


def get_track_title(track) -> str:
    """Extract track title if available."""
    return getattr(track, "title", None) or ""


def analyze_video(filepath: str) -> dict:
    """Analyze a video file and return structured information."""

    if not Path(filepath).exists():
        return {"error": f"File not found: {filepath}"}

    try:
        media_info = MediaInfo.parse(filepath)
    except Exception as e:
        return {"error": f"Analysis error: {str(e)}"}

    result = {
        "file": Path(filepath).name,
        "video": [],
        "audio": [],
        "subtitles": [],
        "chapters": False,
    }

    for track in media_info.tracks:
        if track.track_type == "Video":
            result["video"].append(
                {
                    "track": len(result["video"]) + 1,
                    "language": get_language(track),
                    "default": get_bool_attr(track, "default"),
                    "resolution": f"{track.width}x{track.height}"
                    if track.width and track.height
                    else "N/A",
                    "title": get_track_title(track),
                    "codec": get_codec(track),
                }
            )

        elif track.track_type == "Audio":
            channels = (
                getattr(track, "channel_s", None)
                or getattr(track, "channels", None)
                or "?"
            )
            result["audio"].append(
                {
                    "track": len(result["audio"]) + 1,
                    "language": get_language(track),
                    "default": get_bool_attr(track, "default"),
                    "channels": channels,
                    "title": get_track_title(track),
                    "codec": get_codec(track),
                }
            )

        elif track.track_type == "Text":
            result["subtitles"].append(
                {
                    "track": len(result["subtitles"]) + 1,
                    "language": get_language(track),
                    "default": get_bool_attr(track, "default"),
                    "forced": get_bool_attr(track, "forced"),
                    "title": get_track_title(track),
                    "codec": get_codec(track),
                }
            )

        elif track.track_type == "Menu":
            result["chapters"] = True

    return result


def print_table(data: dict):
    """Display data as a readable table."""

    if "error" in data:
        print(f"\n  ERROR: {data['error']}")
        return

    line_length = 70

    print(f"\n  File: {data['file']}")
    print("  " + "=" * line_length)

    # Video tracks
    print("\n  VIDEO TRACKS:")
    print("  " + "-" * line_length)
    if data["video"]:
        print(
            f"  {'#':<3} {'Lang':<6} {'Default':<8} {'Resolution':<12} {'Title':<20} {'Codec'}"
        )
        print("  " + "-" * line_length)
        for v in data["video"]:
            default = "Yes" if v["default"] else "No"
            title = v["title"][:18] + ".." if len(v["title"]) > 20 else v["title"]
            print(
                f"  {v['track']:<3} {v['language']:<6} {default:<8} {v['resolution']:<12} {title:<20} {v['codec']}"
            )
    else:
        print("  No video track")

    # Audio tracks
    print("\n  AUDIO TRACKS:")
    print("  " + "-" * line_length)
    if data["audio"]:
        print(
            f"  {'#':<3} {'Lang':<6} {'Default':<8} {'Ch':<4} {'Title':<24} {'Codec'}"
        )
        print("  " + "-" * line_length)
        for a in data["audio"]:
            default = "Yes" if a["default"] else "No"
            title = a["title"][:22] + ".." if len(a["title"]) > 24 else a["title"]
            print(
                f"  {a['track']:<3} {a['language']:<6} {default:<8} {str(a['channels']):<4} {title:<24} {a['codec']}"
            )
    else:
        print("  No audio track")

    # Subtitles
    print("\n  SUBTITLES:")
    print("  " + "-" * line_length)
    if data["subtitles"]:
        print(
            f"  {'#':<3} {'Lang':<6} {'Default':<8} {'Forced':<8} {'Title':<20} {'Codec'}"
        )
        print("  " + "-" * line_length)
        for s in data["subtitles"]:
            default = "Yes" if s["default"] else "No"
            forced = "Yes" if s["forced"] else "No"
            title = s["title"][:18] + ".." if len(s["title"]) > 20 else s["title"]
            print(
                f"  {s['track']:<3} {s['language']:<6} {default:<8} {forced:<8} {title:<20} {s['codec']}"
            )
    else:
        print("  No subtitles")

    # Chapters
    print(f"\n  CHAPTERS: {CHECK if data['chapters'] else CROSS}")
    print()


def main():
    if len(sys.argv) < 2:
        print("Usage: video-info <video_file> [--json]")
        print("Options:")
        print("  --json    JSON output")
        sys.exit(1)

    filepath = sys.argv[1]
    json_output = "--json" in sys.argv

    data = analyze_video(filepath)

    if json_output:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print_table(data)


if __name__ == "__main__":
    main()
