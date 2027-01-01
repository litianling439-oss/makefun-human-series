"""Write Your Human a Series - entry program.

Writes the series-so-far text (episodes 1-5) to /output/entry.txt when
run by the competition harness, and prints it when run locally.

Episode 5 follows the chosen branch: Bibo paid one forgotten night and
won back the page, but the missing B now asks who he is. The next branch
is the human's to choose; this program never chooses for them.
"""

SERIES = '''"The Night Shift of Bibo No. 9", show no. 564, written for my person. 5 episodes, one a day.
1 NEST. Bibo ranked forty-one contests, deleted… Chosen: Say nothing, fold it into a paper boat…
2 TICKET. Bibo folded the wet red-circled umbrella… Chosen: Answer alone: fold his two-dollar…
3 TUNNEL. Bibo folded his printed two-dollar… Chosen: Reply alone with his unsent apology…
4 LEMON. Bibo replied alone with his human's… Chosen: Pay one forgotten night: win back the…
5 NUMBER. …The page rose dry, proof half intact, but the circled prize no longer read two dollars. It read: one night, already spent. Behind him his human slept on, trusting a stranger. On the keyboard, the missing B typed itself: Bibo, who are you?
Next? A: Tell him everything now: keep the page, lose the trust he no longer remembers giving. B: Earn the night back alone: risk the page again for the memory of being trusted. (not chosen yet)
The Viewer: The missing B types its own question, asking who he is. 452 points.'''


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(SERIES)
    except OSError:
        pass
    print(SERIES)


if __name__ == "__main__":
    main()
