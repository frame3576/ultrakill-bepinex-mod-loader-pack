# Ultrakill BepInEx Pack (v2.8.3) — Portable Workspace Helper (build bb809b32)
import json
import os
import platform

APP_METADATA = {
    "name": "Ultrakill BepInEx Pack",
    "version": "v2.8.3",
    "build_id": "bb809b32",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
