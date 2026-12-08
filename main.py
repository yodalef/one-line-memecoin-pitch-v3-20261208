# One-Line Memecoin Pitch
# FOMOsaurus, a coin that keeps dying and returning larger.
# Holders digging it back up is what brings it back each time.
# Extinction is the marketing: every comeback starts from a grave.
import os

PITCH = "FOMOsaurus: the coin that dies every cycle and comes back bigger, because its holders keep digging it up."
MAX_LEN = 160

def get_pitch():
    pitch = PITCH.strip()
    if not pitch:
        raise ValueError("pitch must not be empty")
    if len(pitch) > MAX_LEN:
        raise ValueError(f"pitch is {len(pitch)} chars, over the {MAX_LEN} limit")
    return pitch

def save_pitch():
    pitch = get_pitch()
    target = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(pitch + "\n")

if __name__ == "__main__":
    save_pitch()
