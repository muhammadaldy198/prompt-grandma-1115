# Explain job to grandma, prompt-engineer confession.
# Rubric first: one sentence, modern job plain, laugh,
# kitchen-table comparison, at most twenty-five words.
# Victim is the robot, consequence stolen credit punch.
import os

TEXT = ("Grandma, I'm a prompt engineer: I beg the robot "
        "politely until it does my homework, then I take "
        "the credit.")


def main():
    outdir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w") as fh:
        fh.write(TEXT + "\n")


main()
