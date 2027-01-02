# Healthbridge story studio

One animated story a day, in five languages: Bangla (bn), Russian (ru), Arabic (ar), English (en), French (fr).

## A new look every day (most important rule)
On 1 Jan 2027 the owner said: "why you are always making same kind of animation and character. it can not grow my channel. you need to think differently. always change the style, character and animation." This is newer than, and replaces, any older sentence that says to reuse characters and props. So every day has:
- a NEW art style, NEW characters, a NEW world and a NEW kind of movement. Somebody scrolling past must not think "that one again".
- a new way to tell it as well: characters who talk to each other, a detective case, a sports commentary, a game level, a nature film, a cooking show, a silent film...
- new music and a new caption look that fit the style.
The flat cartoon family, the presenter in the green jacket, the parrot and the wipes of 28-31 Dec 2026 (`kit.py`, `engine.py`) are retired: do not use them again. `styles.md` lists what has been used and what could come next: pick one, mark it used, and add new ideas so that 7 are always waiting. Do not repeat a style, a cast or a colour world. Only the facts stay the same every day: the honesty rules, the logo badge, the phone number and the disclaimer.
Build each new look as its own small cast or set file (as `clay/cast_fable.js` does), and try the characters out large (`clay/cast_test.js`) before writing scenes.

Why: short English text videos (3-28 Dec 2026) averaged 38 views on YouTube and 2.5 seconds watched on Facebook. The owner asked for longer, richer animation in many languages.

## Files
- `clay/` the 3D studio (three.js in a headless browser), the default engine now. `engine.js` has materials, soft shapes (`ball`, `cap`, `cyl`, `cone`, `block`, `ring`, `lathe`, `Hose` = bendy limb, `Eye`), `shot()` = camera and light, `shake`, 3D digits (`glyph`), signs (`tex`, `decal`, `words`), flat text on top (`txt`, `paper`, `shownText`), word-by-word `captions` in the colour of the speaker, `mouth(role, t)`, `flags`, `logo2`. Change materials, light, colours, shapes, captions and frame rate to get another style: clay is only one of many things it can do. `render.js` makes contact sheets and films, `render_all.sh` does all five languages, `timeline.py` makes the times and the soundtrack (plucked strings, whistle, clarinet, sound effects; write new music for a new style).
- `voxel/engine.js` a second look on the same base: models made of blocks (`vox`, `Vox.mesh`), camera without perspective (`iso`), pixel letters (`pt`, `pbox`, `heart`), a dialogue box that fills word by word (`dialog`). Renders 4 times faster than clay, at 30 pictures a second (`"fps": 30` in story.json).
- `gloss/` a third look on the same base: shiny toys that come alive. `engine.js` has `gls()` (shiny material), `Sheet` (a card that bends, leans, twists, stretches, crumples: give it any texture), `Mouth` (open with teeth and tongue, or a line), `badge` / `pill` / `T2` (words on top in Rubik and Anek Bangla), `caps` (big outlined captions, the spoken word jumps in the colour of the speaker), `texG`, `proj`. `cast_night.js` has Ticket, Slipper, Calendar, Stamp; `cast_test.js` shows a cast in large. 30 pictures a second, about 8 minutes a language.
- `styles.md` looks and formats already used and waiting.
- `setup.sh` installs tools, voices and the speech checker (run first).
- OLD flat cartoon, retired: `kit.py` characters (`person`: son, father, mother, guide, officer, doctor, doctor2, doctor3, surgeon (theatre cap), homedoc, aunt, aunt2, uncle, grandpa), props (`paper`, `hospital`, `plane`, `cloud`, `coin`, `badge`, `bubble` (speech), `logo`, `suitcase`, `tins`, `passport`, `umbrella`, `bird`, `parrot`...), text for all five languages.
- OLD flat cartoon, retired: `engine.py` timeline, word-by-word captions, backgrounds (`bg_room`, `bg_sofa`, `bg_hall`, `bg_studio`, `bg_sky`, `bg_airport`, `bg_cabin`), `panels` (presenter under a picture panel), `endcard`, icons, sound effects, music, rendering.
- `voice.py` voices with an automatic check of every line. `who` + `cast` in `story.json` give every character its own voice: `sid` 0-4 women, 5-9 men, `speed`, `pitch` in semitones. Bangla has one voice, so its characters differ by pitch.
- `queue.sh` puts finished videos and captions in `queue/<date>/`.
- `stories/<date>-<slug>/story.json` words, speakers, labels, captions, timing. `scenes.js` the shots and `sound.py` the music and sounds of that story (`scenes.py` in the retired ones).
- `ideas.md` story list and what has been used. `results.json` weekly numbers.
`stories/2027-01-02-ticket-slipper` is the best technical example (it frames every shot with `fr(half width in units, x, lift, screen height of the floor)`, so nothing is cut off at the sides; a 9:16 picture is only about 4.5 units wide when a figure is 3 units tall). `stories/2027-01-01-fox-cure` and `stories/2027-01-01-level-one` are also technical examples for films in which the characters speak (`story.json`, `scenes.js` with one function per shot, `sound.py`, which can bring its own music). Do not copy their look. Read every word on the contact sheets in large before rendering: one pixel font joined the letters f and i so that "final" became a rude word, and drew B, C and 2 like other letters. The four stories before it are the retired flat cartoon.

## Making a story
1. `story.json`: about 16-20 short lines per language (35-46 s of speech, 45-58 s video, never over 85 s). Same number of lines in every language. Write each language naturally, not word for word. `who` names the speaker of every line; prefer characters who speak to each other over a narrator. `gaps` = the pause after each line: leave 0.8 s or more where a joke needs to land.
2. `scenes.js`: NEW characters and sets, one function per shot, hard cuts like a film (change the camera angle and distance at every line). Times come from `TL.T[i]`, `TL.E[i]` (start and end of line i) and `TL.sent(i)` (start of every sentence in line i), never fixed seconds, because each language has a different length. Text on screen comes from `S.<label>`, numbers from `dig()`. `AR` is True for Arabic. Keep the hook and the faces between y = 130 and y = 1400, captions sit at about y = 1460.
3. `python3 voice.py stories/<slug> all`. If a language runs long, shorten its lines first; `"speed": {"bn": 1.18}` in `story.json` also speaks that language a little faster. Fix any line marked CHECK: reword it, or give a phonetic spelling under `say`. A short Bangla line may read as CHECK while what was heard is the same sounds in another script; that is fine.
4. `python3 clay/timeline.py stories/<slug> all`, then `node clay/render.js stories/<slug> <lang> still` for all five languages (about 1 minute each). LOOK at every contact sheet, and at single moments in large (`still 3.2,7.9 540`): no text cut off, overlapping or running outside its box, no missing letters, faces not covered by hands, props or captions, first frame already shows the full hook.
5. `clay/render_all.sh stories/<slug>` in the background (about 10-15 minutes a language, 1080 x 1920 at 15 pictures a second, so start before 15:00 India time), then look at a few frames of the finished files.
6. `./queue.sh stories/<slug> <date>`, commit, push, and check that each `video_url` answers 200.

## What makes people stay
- First frame: the whole hook, readable, with a character and a conflict already on screen. The first line says it out loud.
- A story with a turn: a family makes a choice, something goes wrong, somebody small or unexpected stops it, the fix is shown, all is well.
- What worked so far (first day of numbers only): "Two doctors" (30 Dec), where every step was its own scene with a joke and the parrot, was watched 5.0 s on average on Facebook, against 2.9 s and 3.0 s for the first two stories, and its Russian version had the most views of that week on YouTube and Instagram. On Instagram it was watched 25 s on average and only 23 percent skipped it, against 7-12 s and about 50 percent for the others.
- Checked again on 2 Jan 2027: "Two doctors" stays far ahead (Russian: about 1,350 views on YouTube and 1,200 on Instagram; on Facebook watched 7.6 s in French, 6.2 s in Bangla, 6.1 s in English), against 2-4.5 s for the stories before and after it. Its recipe is a quarrel between two sides and a funny wrong decision. Prefer that over a list or a quiz.
- A small thing that runs through the whole film and pays off in the last second (somebody who sleeps through everything and then wakes up) is a reason to stay, and a question for the comments.
- Something new to look at every 2-3 seconds: a new prop, expression, move or scene. Jokes in the drawing are welcome. Never plain text on a dark background.
- Something to count, spot or wait for (the row of five flags that fills up, a snail that hides in the scenes) gives a reason to stay and to comment.
- Let the viewer take part: a choice with a short countdown, then the answer. Leave about 2.5 s of silence in `gaps` for it.
- One useful idea per video. The advice comes before the brand. The brand is only in the last 10 seconds.
- Ends with "Send this to someone planning treatment in India".

## Honesty rules (medical content)
- Stories are invented, so every story shows the "Illustrative story" label in the opening scenes and in the caption.
- No invented patients presented as real, testimonials, success rates, prices, discounts or promises of results or cures. No hospital names. No medical advice: "ask your doctor / the hospital".
- Healthbridge is a coordinator, not a hospital. Every video ends with "Licensed hospitals provide all medical care." in its language.
- Allowed facts: Healthbridge collects written opinions and itemised estimates from hospitals the patient chooses, free of charge; helps with the hospital invitation letter and e-Medical visa guidance, flights, airport pickup, stay, interpreters, follow-up. Check https://www.healthbridgeintl.com before using any other claim or figure.
- Visa content: check the current rule on the official Indian e-Visa site that day, and tell viewers to check it too.
- Contact: WhatsApp +91 87961 77360 only (never 95997...). Website healthbridgeintl.com.
- The logo is the bridge badge drawn by `logo2()` (flat) or built in 3D as in `stories/2027-01-01-fox-cure`. No photos of people. No other companies' logos, no copyrighted characters or music.

## Captions (`posts` in story.json)
`yt_title`: hook first, under 90 characters, then ` #Shorts`. `caption`: hook, 3-5 short useful lines, the "send this" line, one easy question, WhatsApp and website, the disclaimer, 3-5 hashtags in that language for that market. `yt_tags`: 6-10.

## Posting times (India time), done by the posting task
Facebook Reels only: Bangla 19:23, Russian 20:23, Arabic 21:23, English 22:23, French 00:23 (after midnight, same story).
YouTube and Instagram are NOT automatic. On 29 Dec 2026 the owner said he uploads to both himself, from the five videos and captions sent to him every morning, and that nothing is to be uploaded to Instagram automatically. So the morning task sends him all five videos plus, for each language, the YouTube title and the caption, ready to copy.

When the owner uploads to Instagram, the video is often shared to the Facebook Page as well, so the same story can appear there twice. On 31 Dec and 1 Jan the second copy of the English video reached 1 person, the first 123 and 191.

## Housekeeping
Delete `queue/` folders older than 7 days (posted videos stay on Facebook and YouTube). Do not touch `videos/`, `posts/` or `assets/`.

## Known limit
On 28 Dec 2026 Windsor.ai accepted 1 YouTube upload a day on the current plan (reset at midnight Pacific time) and refused the other languages. Facebook accepted all five.
