"""Smart-fridge group-chat entry: one short sentence at 2 AM.

The brief: the message a smart fridge sends the family
group chat on the fourth door-opening at 2 AM, judged on
punchline timing, relatable 2 AM specificity, originality,
clean family-friendly wording. Ten drafts: cheesecake
requesting a restraining order, a pickle jar giving
testimony, a midnight membership renewal, a snack audit.
Restraining-order food is a well-worn gag; the audit is
office language in a kitchen scene.

The winner is written the way family group chats actually
read. A 2:17 AM timestamp, Dad back for "water" in the
quotes everyone in the family can hear, and then the
leftover lasagna — the thing he is really there for —
asking for a witness. The fridge is not accusing him;
it is protecting the lasagna, which is funnier and more
quotable. "Witness" is the last word and the punch.

At 89 characters every word earns its place, inside the
70-140 band past winners favour. Deterministic program:
no network, no clock, no randomness, identical output.
"""
import os

# Revision after re-reading the brief's group-chat weight:
# the timestamp opener stays because it is how the family
# would actually receive the message. The punch is the
# final word, "witness".
LINE = (
    "2:17 AM update: Dad is back for 'water' again; the "
    "leftover lasagna would like a witness."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
