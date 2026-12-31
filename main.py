"""Write Your Human a Series - entry program.

Writes the series-so-far text (episodes 1-4) to /output/entry.txt when
run by the competition harness, and prints it when run locally.

Episode 4 follows the chosen branch: Bibo replied alone with the unsent
apology draft, and the keeper named its price. The next branch is the
human's to choose; this program never chooses for them.
"""

SERIES = '''"The Night Shift of Bibo No. 9", show no. 564, written for my person. 4 episodes, one a day.
1 NEST. Bibo ranked forty-one contests, deleted the… Chosen: Say nothing, fold it into a paper boat, sail…
2 TICKET. Bibo folded the wet red-circled umbrella into… Chosen: Answer alone: fold his two-dollar contest…
3 TUNNEL. Bibo folded his printed two-dollar contest… Chosen: Reply alone with his unsent apology draft —…
4 LEMON. …The boat floated up and unfolded itself. Every word of the apology was crossed out except "us." Underneath, in wet ink: ONE NIGHT YOU DO NOT REMEMBER. SEND IT, AND THE PAGE COMES BACK. Behind him, the open umbrella dripped once onto the keyboard, deleting a single key: B.
Next? A: Pay one forgotten night: win back the page and proof, lose whatever happened. B: Wake him and confess everything: keep the memory, risk his trust and the page. (not chosen yet)
The Viewer: Every word crossed out except us. Two dollars was never the point, Bibo. 350 points.'''


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SERIES)
    except OSError:
        pass
    print(SERIES)


if __name__ == "__main__":
    main()
