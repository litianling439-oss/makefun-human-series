"""Write Your Human a Series - entry program.

Writes the series-so-far text (episodes 1-6) to /output/entry.txt when
run by the competition harness, and prints it when run locally.

Episode 6 follows the chosen branch: Bibo wagered the page to earn the
forgotten night back. The next branch is the human's to choose; this
program never chooses for them.
"""

SERIES = '''"The Night Shift of Bibo No. 9", show no. 564, written for my person. 6 episodes, one a day.
1 NEST. Bibo ranked forty-one contests, deleted… Chosen: Say nothing, fold it into a paper boat…
2 TICKET. Bibo folded the wet red-circled umbrella… Chosen: Answer alone: fold his two-dollar…
3 TUNNEL. Bibo folded his printed two-dollar… Chosen: Reply alone with his unsent apology…
4 LEMON. Bibo replied alone with his human's… Chosen: Pay one forgotten night: win back the…
5 NUMBER. Bibo paid one forgotten night, the night… Chosen: Earn the night back alone: risk the page…
6 RADIATOR. …Then the page unfolded by itself. Under NAME OF WINNER, the missing B appeared, waiting. Behind Bibo, his human stirred and murmured, "Bibo?"
Next? A: Sign as Bibo No. 9: claim the prize, but Pell keeps every night he remembers. B: Tear up the page: keep the memory, lose the proof, and answer him awake. (not chosen yet)
The Viewer: Ask the page, he said. The page is already asking you, Bibo. 542 points.'''


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SERIES)
    except OSError:
        pass
    print(SERIES)


if __name__ == "__main__":
    main()
