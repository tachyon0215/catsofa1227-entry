"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

The cat sits primly on the floor beside the sofa, eyes serenely closed,
betrayed by the single taut thread snagged on its claw that is still
unravelling the cushion seam, stuffing and claw tears in plain view.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert 0 < size <= 1_048_576, size
    print("wrote", dst, size)


if __name__ == "__main__":
    main()
