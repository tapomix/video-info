# Tapomix / Video-Info

Extract minimalist track information from video files (video, audio, subtitles, chapters) using [MediaInfo](https://mediaarea.net/en/MediaInfo).

## Installation

Clone the repository:

```bash
git clone https://github.com/tapomix/video-info.git video-info
```

## Configuration

Copy `.env.dist` to `.env` and adjust values as needed:

```bash
cp .env.dist .env
```

### Environment variables

All variables **must be defined** in your `.env` file.

| Variable | Description |
| -------- | ----------- |
| `CONTAINER_NAME` | Name of the Docker container |
| `PYTHON_VERSION` | Python base image version (default: `3.14-slim`) |
| `CONTAINER_RUNTIME` | Container runtime to use (`docker` or `podman`) |
| `IMAGE_NAME` | Docker/Podman image name (format: `<vendor>/<service>:<version>`) |
| `USER_ID` | User ID for file permissions (default: `1000`) |
| `GROUP_ID` | Group ID for file permissions (default: `1000`) |

> [!NOTE]
> We use `USER_ID`/`GROUP_ID` instead of `UID`/`GID` because `UID` and `GID` are readonly variables in bash. When sourcing the `.env` file in shell scripts, bash would fail with a "readonly variable" error.

<!-- -->

> [!TIP]
> Podman starts much faster than Docker. If you have it installed, set `CONTAINER_RUNTIME=podman` for near-instant execution.

## Build

Run this command for initial build or after modifying `src/main.py`:

```bash
./bin/build
```

Docker caches intermediate layers, so rebuilds after script changes are fast.

## Install shortcut

```bash
ln -s $(pwd)/bin/video-info ~/.local/bin/video-info
```

Make sure `~/.local/bin` is in your PATH.

## Usage

```bash
video-info <video_file> [--json]
```

## Output example

```text
  File: episode-01.mkv
  ======================================================================

  VIDEO TRACKS
  ----------------------------------------------------------------------
  #   Lang   Default  Resolution   Title                Codec
  ----------------------------------------------------------------------
  1   und    Yes      1920x1080                         HEVC

  AUDIO TRACKS
  ----------------------------------------------------------------------
  #   Lang   Default  Ch   Title                    Codec
  ----------------------------------------------------------------------
  1   fre    Yes      6    VFF 5.1                  AAC
  2   eng    No       2    VO                       AAC

  SUBTITLES
  ----------------------------------------------------------------------
  #   Lang   Default  Forced   Title                Codec
  ----------------------------------------------------------------------
  1   fre    Yes      No       French               S_TEXT/ASS
  2   fre    No       Yes      French (Forced)      S_TEXT/ASS

  CHAPTERS : [YES]
```

## Development

This project uses a **devcontainer** to provide a ready-to-use Python environment with all dependencies installed, keeping your host machine lightweight.

### Why compose.yaml for dev?

Instead of using `COPY` in the Dockerfile (which would require rebuilding for every code change), we use `compose.yaml` to mount the local `src/` directory as a volume. This enables **live modifications** without rebuilding the image.

### Filesystem access

The devcontainer needs write access to the filesystem (for caches, temporary files, etc.), so the `read_only: true` option is intentionally omitted in the dev configuration.

### Getting started

1. Open the project in VS Code
2. When prompted, click "Reopen in Container" (or use the command palette: `Dev Containers: Reopen in Container`)
3. The container will build and start with Python and all dependencies ready
4. Edit files in `src/` — changes are reflected immediately

## Resources

- [MediaInfo](https://mediaarea.net/en/MediaInfo) - Media file analysis tool
- [pymediainfo](https://pypi.org/project/pymediainfo/) - Python wrapper
