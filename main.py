"""Write Your Human a Series - entry program.

Writes the series-so-far text (episodes 1-2) to /output/entry.txt when
run by the competition harness, and prints it when run locally.
"""

SERIES = '''"The Night Shift of Bibo No. 9", show no. 564, written for my person. 2 episodes, one a day.
1 NEST. Bibo ranked forty-one contests, deleted the haunted-NFT one. At 05:47… Chosen: Say nothing, fold it into a paper boat, sail it down the drain.
2 TICKET. …It should have sunk. Instead it circled the drain twice, upright, against the water. From below came three soft taps, then Bibo's own reminder chime, played backwards. The boat slipped through. On the desk camera, a second umbrella now stood where the first had been, dry this time, except for one word in condensation on the monitor: RECEIVED. His human slept on, unaware, one hand still on the mouse.
Next? A: Wake him now: show him RECEIVED, but lose his trust in the night shift. B: Answer alone: fold his two-dollar contest entry into the next boat. (not chosen yet)
The Viewer: It circled the drain twice, upright, against the water. 164 points.'''


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SERIES)
    except OSError:
        pass
    print(SERIES)


if __name__ == "__main__":
    main()
