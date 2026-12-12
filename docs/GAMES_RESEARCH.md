# Games for Cherry: research and recommendations

Written 2026-11-19. Research only, no code.

How to read this doc: **[verified]** means I checked it in a source listed at the end.
**[opinion]** means it is my judgment or an estimate, not something I checked.

## 1. What the toy can do (the limits games must fit)

From M5Stack's StickS3 docs and CNX Software's review **[verified]** [1][2]:

- **Screen:** 1.14", 240x135 in landscape. Big shapes and faces work. Text must be large and short.
- **Inputs:** two buttons (KEY1 on the front, KEY2 on the side). There is no touch screen.
  A BMI270 motion sensor detects shake, tilt and stillness.
- **Sound:** a 1 W speaker and a microphone. M5Stack warns: on battery, keep volume below 75%
  or the board can reboot.
- **IR:** an infrared transmitter and receiver. (They could let two Cherrys "talk" one day.)
- **Battery:** 250 mAh, charged over USB-C. That is small, so expect short play sessions
  per charge **[opinion]**.

Design rules that follow:

- **Four moves are enough.** Every game below uses only: press A, press B, shake, tilt
  left or right (plus "hold still").
- **Voice first, few words on screen.** A 7-year-old is still learning to read. Single big
  Hebrew letters or numbers are fine. Sentences should be spoken **[opinion]**.
- **Hebrew is gendered.** Record every line in the feminine form, addressed to her
  ("בואי נשחק!", not "בוא נשחק!"). Using a script file keeps that consistent **[opinion]**.
- **Every line is written in advance** (project rule). Each game below lists the lines it needs.

### Audio storage check (do this before recording a lot)

Estimates by arithmetic **[opinion, not measured]**:

- Plain WAV, 16 kHz mono 16-bit = 32 KB/second. 1.5 MB of storage holds about **45 seconds**.
- MP3 at 32 kbps = 4 KB/second. 1.5 MB holds about **6 minutes**, and 4 MB about **17 minutes**.
- The current `default_8MB.csv` partition table has room for two app copies. That leaves
  roughly 1.5 MB for files **[opinion, check the file]**. A custom partition table with one
  app copy plus a bigger file area would free several MB.

So: use MP3 (or another compressed format), and decide on the partition table in the
"sounds and voice" milestone, before the games.

## 2. Game ideas (12)

Effort: **easy** = about one session, reuses what exists. **medium** = new drawing or
input logic. **hard** = lots of art or recordings. All effort ratings are **[opinion]**.

### 1. Guess my feeling (איך צ'רי מרגישה?)
- **Play:** Cherry shows a face (happy, sad, surprised, sleepy, dizzy) and asks "Am I happy?"
  A = yes, B = no. Cherry reacts with a giggle or a "not quite, I'm *sleepy*!"
  Later level: Cherry says a tiny situation ("I dropped my ice cream"), and she picks the
  face with A/B.
- **Why it's good:** naming feelings is a core social-emotional skill at this age
  **[opinion]**. It uses the faces we already have.
- **Assets:** 3-4 new faces (sad, surprised, sleepy). About 15 lines: one question per
  feeling, "yes!", "not quite", feeling names, 3-4 tiny situations.
- **Effort:** easy.

### 2. Copy me (תעשי כמוני)
- **Play:** like Simon. Cherry does a sequence of moves, each with its own colour and sound:
  "press A, shake, tilt left". She repeats it. Each round adds one move. Gentle ending
  ("wow, 6 in a row!"), never "you lost".
- **Why it's good:** Simon-style sequence tasks are used in research to measure children's
  working memory **[verified that they are used]** [3]. Fun and replayable **[opinion]**.
- **Assets:** 4 move icons with colours, 4 short tones, about 10 lines ("your turn",
  "great!", numbers 1-10 for the score, "let's try again").
- **Effort:** medium (tilt detection plus the sequence logic).

### 3. Dance and freeze (רוקדים וקופאים)
- **Play:** Cherry plays music and she dances holding Cherry (or with Cherry on the table).
  The music stops, Cherry says "freeze!", and the motion sensor checks she holds still for
  3 seconds. Silly faces when she wobbles.
- **Why it's good:** gets her moving, laughs, works with friends or siblings **[opinion]**.
- **Assets:** 2-3 short music loops (royalty-free or made for Cherry), about 8 lines
  ("freeze!", "dance!", "you're a statue!", "I saw a wiggle!").
- **Effort:** medium (stillness detection is easy, the music takes storage).

### 4. Count the cherries (כמה דובדבנים?)
- **Play:** Cherry shows 1-10 cherries. She presses A that many times, then B to answer.
  Level 2: "2 cherries plus 3 cherries" with an animation.
- **Why it's good:** counting and small additions fit grade 1-2 math **[opinion]**.
- **Assets:** a cherry drawing (later her own drawing!), numbers 1-20 spoken,
  about 8 lines.
- **Effort:** easy to medium.

### 5. Letter hunt (איזו אות?)
- **Play:** Cherry says a word ("ארנב") and shows two big Hebrew letters (א / מ).
  Tilt left or right to pick the first letter. Later: last letter, or count syllables
  with button presses.
- **Why it's good:** first-sound awareness supports learning to read **[opinion]**.
  One big letter avoids the right-to-left text problem on this screen.
- **Assets:** a Hebrew font with the 22 letters (just the glyphs), 30+ words spoken,
  letter names spoken. More recordings than other games.
- **Effort:** medium to hard (mostly recording).

### 6. Hot potato (תפוח אדמה לוהט)
- **Play:** a party game. Cherry ticks and giggles while kids pass it around. At a random
  time it says "Boom! You're it" with a funny face. Shake to start again.
- **Why it's good:** a family game, not screen time **[opinion]**.
- **Assets:** tick sound, a few funny "boom" lines.
- **Effort:** easy.

### 7. Cherry decides (צ'רי מחליטה)
- **Play:** she asks a silly question out loud, shakes Cherry, and Cherry gives a silly
  answer ("only if a giraffe says yes!"). Like a magic 8-ball but only silly answers.
- **Safety note:** answers must never sound like real advice. Keep them nonsense
  **[opinion]**.
- **Assets:** 15-20 silly answers.
- **Effort:** easy.

### 8. Carry the egg (ביצה בכפית)
- **Play:** an egg sits on Cherry's screen. She walks across the room holding Cherry flat.
  Tilt too far and the egg wobbles, then falls with a cartoon "splat" (and comes back).
  Level 2: a ball rolls on screen and she steers it into a basket by tilting.
- **Assets:** egg and ball drawings, 5 lines, a splat sound.
- **Effort:** medium.

### 9. Feed and care for Cherry (מטפלים בצ'רי)
- **Play:** a gentle pet. Press A to give a snack (a picked food), shake to play, B to
  tuck in at bedtime. Cherry thanks her and shows a happy face.
- **Safety note:** Cherry never gets sick, sad or "dies" from neglect, and never asks her
  to come back. That would break the no-pressure rule in CLAUDE.md **[opinion]**.
- **Assets:** 4-5 food pictures, sleeping face, about 12 lines.
- **Effort:** medium.

### 10. Choose the story (הסיפור שלי)
- **Play:** Cherry tells a short story in pieces. At each choice: "go to the forest (A)
  or the sea (B)?". 3 choices = 8 endings.
- **Why it's good:** listening in Hebrew, imagination. She could help invent the story
  **[opinion]**.
- **Assets:** a lot of audio. One 3-choice story is about 15 clips and 3-5 minutes.
  Simple pictures for each scene.
- **Effort:** hard (storage and recording).

### 11. Breathe with Cherry (נושמים עם צ'רי)
- **Play:** not a game but a calm-down tool. A circle grows (breathe in) and shrinks
  (breathe out) 5 times, with a soft voice. Good before bed.
- **Assets:** about 4 lines, a soft sound.
- **Effort:** easy.

### 12. Joke and riddle box (בדיחות וחידות)
- **Play:** press A for a kid joke or riddle; B for the answer.
- **Assets:** 20+ joke/riddle pairs in Hebrew. The hard part is writing good ones.
  A grown-up can help pick ones she finds funny.
- **Effort:** easy to build, content takes time.

**One more idea:** Cherry has an IR sender and receiver [1]. Two Cherrys could "wave hello"
or play together later. Not worth it until there is a second device **[opinion]**.

## 3. Shared building blocks (needed before any game)

**[opinion]**

1. **Sound player:** play a numbered clip from the file area at a safe volume.
2. **Script file:** one table (in English, for us) of clip number, Hebrew text, and
   which game uses it. This is also the list you send to ElevenLabs, and the list of
   everything Cherry can say, so it doubles as the safety review.
3. **Game menu:** for example, hold KEY1 for 2 seconds to enter the menu, tilt to pick a
   game, Cherry says the game's name, press A to start.
4. **Tilt input:** left/right from the motion sensor.

## 4. Recommended top 3 (after the face milestone)

**[opinion]**

1. **Guess my feeling.** The easiest first game. It reuses the faces and only needs yes/no
   with two buttons. It forces us to build the sound player and the script file, which
   every other game needs. Later, the faces she draws can slot right into it.
2. **Copy me.** The best replay value for the hardware. It uses all four moves, so it
   proves out tilt and shake input that games 3, 5 and 8 reuse. Little audio needed.
3. **Dance and freeze.** The most physical and social. Kids at 7 love it, it works
   with friends, and the logic is simple. It also tests music playback and storage.

Why not the learning games first: Letter hunt and Choose the story are the most
"valuable" but need the most recordings. Better to learn what she actually likes
from the first three, then invest in the big recording batch.

Suggested order of milestones: sounds and voice (player, script file, partition) →
Guess my feeling → Copy me → Dance and freeze. Each one is one session with testing,
per the project rules.

## Sources

1. M5Stack StickS3 docs: https://docs.m5stack.com/en/core/StickS3
2. CNX Software, StickS3 review (Jan 2026): https://www.cnx-software.com/2026/01/23/m5stack-sticks3-esp32-s3-mini-iot-dev-kit-features-1-14-inch-color-display-speaker-and-mic-for-voice-interaction/
3. "Working memory in children assessed with serial chaining and Simon tasks":
   https://www.bohrium.com/paper-details/working-memory-in-children-assessed-with-serial-chaining-and-simon-tasks/813028274551652353-8810
   (only the title was checked)
