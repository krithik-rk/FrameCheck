# FrameCheck

Find missing and zero-byte frames before assembling a Blender or Houdini image sequence. Runs locally with Python 3.9+ and no third-party packages. Leaves files unchanged.

## Quick start

Open a terminal in the folder containing framecheck.py. For files named shot_0001.exr through shot_0240.exr, run

    python framecheck.py "/path/to/renders" "shot_####.exr" 1 240

Use python3 if needed. Each # represents one digit of minimum padding. Quote the pattern. For Blender files like 0001.png, use "####.png". Set the inclusive start and end explicitly to catch gaps at both ends.

## Example output

    Missing: 1,4-6
    Empty: 7
    Re-render: 1,4-7

Exit codes are 0 for complete, 1 for missing or empty frames and 2 for input or access errors. This checks file presence and size only. A nonempty file can still contain damaged image data. Use one folder and pattern per run.

## Tests

    python -m unittest -v

For bug reports, include the OS, Python version, a sample filename, the pattern and expected frame range. Keep production files private.
