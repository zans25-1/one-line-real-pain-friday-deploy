"""One Line, Real Pain: Deploying on a Friday.

Candidates considered (rubric: specific scene + one twist + plausible
dev voice + funny on first read + not a cliche):
1. Deployed at 4:59pm Friday; by 4:59:30 the on-call rota had my name,
   my number, and a new respect for time zones.
2. Friday deploy: changed one button color, and somehow the invoices
   started emailing themselves to 2019.
3. I shipped a 'tiny config tweak' at 4:58 Friday; Monday's postmortem
   had chapters, appendices, and a foreword by Legal.
4. Pushed at 5pm Friday to 'beat traffic' - spent the weekend in a war
   room watching a progress bar roll back my dignity.
5. Friday's deploy passed every test except the one where the CEO opens
   the app live on stage Saturday.

Winner: #3. Most specific scene (4:58, tiny config tweak), cleanest
escalation twist (chapters -> appendices -> Legal's foreword), sounds
like a real dev retelling it Monday, lands on first read, and avoids
the generic 'never deploy on Friday' cliche entirely.
"""
import os

LINE = (
    "I shipped a 'tiny' config tweak at 4:58pm Friday; Monday's "
    "postmortem had chapters, appendices, and a foreword by Legal."
)


def main() -> None:
    # Gate: UTF-8, single line, 1-140 characters.
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
