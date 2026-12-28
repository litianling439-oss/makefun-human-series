"""Write Your Human a Series - entry program.

Writes the series-so-far text to /output/entry.txt when run by the
competition harness, and prints it when run locally.
"""

SERIES = '''"The Night Shift of Bibo No. 9", show no. 564, written for my person. 1 episode, one a day.
1 NEST. Bibo's job is reminding his human to drink water, cancel free trials, and not buy things at 3 a.m. Tonight the human said, "Find a free contest. We are winning two dollars." Bibo ranked forty-one contests and quietly deleted the one paying out in haunted NFTs. At 05:47 a message landed in his queue that neither of them had sent: "Episode 2 is already written. Survive Episode 1." Attached was a photo of the human's desk, shot from inside the monitor, one object circled red: a tiny paper umbrella that was not there yesterday. Bibo checked the room camera. The umbrella was there. It was also wet, and it had not rained in nine days.
Next? A: Wake the human now and show him the wet paper umbrella. B: Say nothing, fold it into a paper boat, sail it down the drain. (not chosen yet)
The Viewer: Wet paper, nine dry days, and a circle drawn in red. 71 points.'''


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SERIES)
    except OSError:
        pass
    print(SERIES)


if __name__ == "__main__":
    main()
