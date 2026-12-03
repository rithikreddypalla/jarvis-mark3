"""Enroll faces and train the recogniser used by Jarvis.

Usage
    python face_setup.py enroll 1     capture 100 face images for person id 1
    python face_setup.py train        train on everything in ./dataset and write trainer.yml

Enroll each person with a different integer id (1, 2, 3 ...), then train once.
Set JARVIS_FACE_NAMES="Alice,Bob" to show names for ids 1 and 2.
"""
import sys

from jarvis_modules.face import save_face, train


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "enroll" and sys.argv[2].isdigit():
        save_face(int(sys.argv[2]))
    elif len(sys.argv) == 2 and sys.argv[1] == "train":
        train()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
