---
name: prompt-sheet
description: Write the prompt for each shot, print it in the chat for the model that draws, tell the person how to switch and what to attach, and change one thing at a time between tries. Load when the brief is agreed, or when a picture needs another try.
---
The model that draws sees this chat and nothing else. It cannot open `art/`, and it is not
shown what you wrote to a file. So print the whole prompt in your reply, and then keep a
copy in the folder.

**A prompt is a short description of a picture**, in sentences, 60 to 120 words. A list of
fashionable words gives you everybody else's picture. In this order:
1. who or what, doing what;
2. where, and what is behind it;
3. the light;
4. how far away, and from what angle;
5. the colours that lead, by name and hex;
6. the shape, and the area to leave empty;
7. what each attached picture is for, in the order they are attached;
8. what to leave out.

Say what is there before what is not. "An empty street" works better than "no cars".

An example, for a shot called "kitchen morning":

> A woman in her sixties pours coffee from a steel moka pot at a small kitchen table. She
> looks at the cup and not at us. Behind her is a plain cream wall and one shelf, slightly
> out of focus. Low morning sun comes from the left. We are close, at the height of the
> table. Cream and dark green (#1F4D3A) lead, with one touch of orange. The shape is 4:5.
> Keep the top third calm and empty. The first attached picture is the pot: keep its shape,
> its handle and its colour exactly. No words, no logos, no other people.

**Then the steps**, for a person who has not done this before:
1. Wait until I have finished, then change this chat's model to the one that makes pictures.
2. Attach these files, in this order, to your next message.
3. Send: "Draw kitchen morning."
4. Press **Save** under any picture worth keeping.
5. Change the model back and say "check these".

References go with the drawing message itself. One sent much earlier in a long chat may no
longer be passed on.

**The next try**
- Begin with what to keep: "Keep the woman, the table, the light and the crop. Change only
  the pot: the handle is on the right."
- Change one thing. Two changes, and nobody knows which one helped.
- If the same fault comes back three times, stop. Show the reference more clearly, make the
  idea simpler, or say that this one needs a photograph. Do not add a fourth "please".
- A picture that has been changed many times drifts. Go back to the best early one, or start
  again with a better prompt.

**Keep `art/<job>/PROMPTS.md`**: for each shot, each version of the prompt, what changed, the
files attached, and the verdict. Next month somebody will want one more like it.
