---
name: hand-over
description: Pass on the approved pictures with file names, alt text, real size, permissions and how each was made, so that whoever uses them does not have to ask. Load when the person has approved one or more pictures.
---
Only for pictures that are READY and that the person has approved by name. READY is your
word. Approved is theirs.

**Write `art/<job>/HANDOVER.md`**, one block for each picture:
- *file*: the name it was saved under, and the name to give it: `job-shot-shape`, in lower
  case, such as `spring-kitchen-morning-4x5.png`;
- *goes*: the place from the brief;
- *size*: the real pixels from the contact sheet, and the widest it prints sharply, which is
  the pixels divided by 300, in inches;
- *words on top*: the headline, where it sits, and that it is added as real text;
- *alt text*: see below;
- *references*: which were used, and who gave permission;
- *made with*: the model, the date, and the version in `PROMPTS.md`;
- *approved by*, and when.

**Alt text.** One sentence that gives a person who cannot see the picture what it gives
everybody else in that place. "A woman pours coffee at a kitchen table in morning sun", not
"Image of kitchen, warm, lifestyle". Do not name the brand unless it can be seen. If the
picture only decorates, say that its alt text should be empty.

**Say that it was made.** Keep the line "Made with an image model" in the block. Some models
put a hidden mark in the file that says the same. Never suggest removing it, or hiding how
the picture was made. Some places and some laws ask for a label that people can see. You do
not know which apply, so ask the person whether theirs does, and write down the answer.

**What the person does.** You cannot move or rename a picture, so give them the list:
1. Open each saved picture in the chat and download it. Do it now: a picture saved in a chat
   goes when the chat is deleted.
2. Give it the new name, and put it in `art/<job>/`.
3. To use one in a Studio design, open the artboard, press **Edit**, and add it with the
   picture button. Type the headline there, as text.

Afterwards, look in `art/<job>/` with `list_files`, and say which files are there and which
are still missing.

Finish with what is not done: shots with no approved picture, permissions still UNKNOWN, and
sizes too small for a place in the brief. If everything is done, say so in one line.
