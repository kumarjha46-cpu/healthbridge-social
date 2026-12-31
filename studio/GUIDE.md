# Healthbridge story studio

One animated story a day, in five languages: Bangla (bn), Russian (ru), Arabic (ar), English (en), French (fr).
Why: short English text videos (3-28 Dec 2026) averaged 38 views on YouTube and 2.5 seconds watched on Facebook. The owner asked for longer, richer animation in many languages.

## Files
- `setup.sh` installs tools, voices and the speech checker (run first).
- `kit.py` characters (`person`: son, father, mother, guide, officer, doctor, doctor2, doctor3, surgeon (theatre cap), homedoc, aunt, aunt2, uncle, grandpa), props (`paper`, `hospital`, `plane`, `cloud`, `coin`, `badge`, `bubble` (speech), `logo`, `suitcase`, `tins`, `passport`, `umbrella`, `bird`, `parrot`...), text for all five languages.
- `engine.py` timeline, word-by-word captions, backgrounds (`bg_room`, `bg_sofa`, `bg_hall`, `bg_studio`, `bg_sky`, `bg_airport`, `bg_cabin`), `panels` (presenter under a picture panel), `endcard`, icons, sound effects, music, rendering.
- `voice.py` narration with an automatic check of every line.
- `queue.sh` puts finished videos and captions in `queue/<date>/`.
- `stories/<date>-<slug>/story.json` words, labels, captions, timing. `scenes.py` the drawings for that story.
- `ideas.md` story list and what has been used. `results.json` weekly numbers.
Read the first story (`stories/2026-12-28-cheaper-hospital`) as the example before writing a new one. `stories/2026-12-29-mum-stopped-airport` shows a second presenter layout (screen above a moving belt, `scP`). `stories/2026-12-30-two-doctors` has no fixed presenter layout: every step is its own scene (copier, butterfly net, quiz show, video call), with `header()` for the numbered title and `sent(i)` for the start time of each sentence inside a line. `stories/2026-12-31-hidden-jar` does the same with things that have faces: `jar()` and `med()` (tablets, drops, inhaler, injection, vitamins, painkillers, herbs), `eyes()` to give any prop a face, and `bits(i)` for the start of every part between commas, so each item lands on its own word.

## Making a story
1. `story.json`: about 16-20 short lines per language (35-46 s of speech, 45-58 s video, never over 85 s). Same number of lines in every language. Write each language naturally, not word for word. Lines spoken by the presenter start at `guide_from`; earlier lines are narration over the story.
2. `scenes.py`: draw NEW scenes for the new story. Reuse characters, props and backgrounds, but not the same scene sequence as an earlier story. Times come from `T[i]`, `E[i]` (start and end of line i) and `SC`, never fixed seconds, because each language has a different length. Text on screen comes from `S['...']` labels, and numbers from `num()`; `LATD` is True where Latin digits are used. Arabic runs right to left: mirror text positions with `AR`.
3. `python3 voice.py stories/<slug> all`. If a language runs long, shorten its lines first; `"speed": {"bn": 1.18}` in `story.json` also speaks that language a little faster. Fix any line marked CHECK: reword it, or give a phonetic spelling under `say`. A short Bangla line may read as CHECK while what was heard is the same sounds in another script; that is fine.
4. `python3 engine.py stories/<slug> <lang> still` for all five languages. LOOK at every contact sheet: no text cut off, overlapping or running outside its box, no missing letters, faces not covered, arms natural, first frame already shows the full hook.
5. `python3 engine.py stories/<slug> <lang> render` for all five (about 35 s each), then look at a few frames of the finished files.
6. `./queue.sh stories/<slug> <date>`, commit, push, and check that each `video_url` answers 200.

## What makes people stay
- First frame: the whole hook, readable, with a character and a conflict already on screen. The first line says it out loud.
- A story with a turn: a family makes a choice, something goes wrong, the presenter stops it, the fix is shown, the family is fine.
- What worked so far (first day of numbers only): "Two doctors" (30 Dec), where every step was its own scene with a joke and the parrot, was watched 5.0 s on average on Facebook, against 2.9 s and 3.0 s for the first two stories, and its Russian version had the most views of that week on YouTube and Instagram. Prefer scenes over a presenter under a picture panel.
- Something new to look at every 2-3 seconds: a new prop, expression, move or scene. Jokes in the drawing are welcome. Never plain text on a dark background.
- One useful idea per video. The advice comes before the brand. The brand is only in the last 10 seconds.
- Ends with "Send this to someone planning treatment in India".

## Honesty rules (medical content)
- Stories are invented, so every story shows the "Illustrative story" label in the opening scenes and in the caption.
- No invented patients presented as real, testimonials, success rates, prices, discounts or promises of results or cures. No hospital names. No medical advice: "ask your doctor / the hospital".
- Healthbridge is a coordinator, not a hospital. Every video ends with "Licensed hospitals provide all medical care." in its language.
- Allowed facts: Healthbridge collects written opinions and itemised estimates from hospitals the patient chooses, free of charge; helps with the hospital invitation letter and e-Medical visa guidance, flights, airport pickup, stay, interpreters, follow-up. Check https://www.healthbridgeintl.com before using any other claim or figure.
- Visa content: check the current rule on the official Indian e-Visa site that day, and tell viewers to check it too.
- Contact: WhatsApp +91 87961 77360 only (never 95997...). Website healthbridgeintl.com.
- The logo is the bridge badge drawn by `logo()`. No photos of people. No other companies' logos, no copyrighted characters or music.

## Captions (`posts` in story.json)
`yt_title`: hook first, under 90 characters, then ` #Shorts`. `caption`: hook, 3-5 short useful lines, the "send this" line, one easy question, WhatsApp and website, the disclaimer, 3-5 hashtags in that language for that market. `yt_tags`: 6-10.

## Posting times (India time), done by the posting task
Facebook Reels only: Bangla 19:23, Russian 20:23, Arabic 21:23, English 22:23, French 00:23 (after midnight, same story).
YouTube and Instagram are NOT automatic. On 29 Dec 2026 the owner said he uploads to both himself, from the five videos and captions sent to him every morning, and that nothing is to be uploaded to Instagram automatically. So the morning task sends him all five videos plus, for each language, the YouTube title and the caption, ready to copy.

## Housekeeping
Delete `queue/` folders older than 7 days (posted videos stay on Facebook and YouTube). Do not touch `videos/`, `posts/` or `assets/`.

## Known limit
On 28 Dec 2026 Windsor.ai accepted 1 YouTube upload a day on the current plan (reset at midnight Pacific time) and refused the other languages. Facebook accepted all five.
