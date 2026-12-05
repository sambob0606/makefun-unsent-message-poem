# SPDX-License-Identifier: MIT
"""Write one original poem about an unsent message to /output/entry.txt."""

import os

POEM = """Drafts

It is still in my phone,
between the weather and a photograph of soup,
the message I typed with my coat half on,
one thumb on the glass, the other on the door.

I wrote: I'm sorry I made your name
sound like a warning in our kitchen.
I wrote: I was wrong about the money,
about the years I kept score.

Then I made tea. I watered the plant
you said would die by spring. It lived.
My phone dimmed. The draft kept its small
blue patience, asking nothing.

Tonight the cursor blinks where I left it,
a held breath in an empty room.
I say the words once to the kitchen,
and they come back truest unsent —
not because I do not mean them,
but because meaning them
was never the hard part.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(POEM)


if __name__ == "__main__":
    main()
