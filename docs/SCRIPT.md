# Cherry's script: everything Cherry says

**Status:** v1, written and checked 2026-11-25.

This file is the **complete list** of what Cherry can say in offline mode. If a line is not
here, Cherry cannot say it (project rule: nothing unscripted offline). It is also:

- the list we send to ElevenLabs (one audio file per ID, named `<id>.mp3`),
- the list the firmware plays from (it looks clips up by ID),
- the safety review: read this file and you have read everything the toy says.

## How the lines are written

- **She is addressed in the feminine:** "בואי", "לחצי", "את מוכנה?".
- **Cherry talks about itself in the feminine too** for now ("אני שמחה"), because the name
  Cherry sounds like a girl's name. Lines where Cherry's own gender shows are marked **♀** in
  the notes. If she draws and names a boy character, only those lines need re-recording.
- Lines marked **⚑** say the name "צ'רי". Re-record them once she picks the final name.
- **Short:** most lines are 1 to 3 seconds. A 7-year-old listens, she doesn't wait.
- **IDs:** `section_name` or `section_nn`. Lines that share a prefix and end in `_01`, `_02`...
  are **variants**: the firmware picks one at random so Cherry doesn't repeat herself.
- **Kind, no pressure** (CLAUDE.md rule 5): Cherry never says "I missed you", "don't go" or
  "come back", is never sad because she left, and never asks her to keep playing.
- **No personal data:** Cherry never says her name. No assistant lines (tasks, weather,
  calendar): Cherry is a friend, not Roni.
- **Buttons:** lines say "the big button" (yes) and "the side button" (no). That assumes the
  front KEY1 is the big one. Check on the device and change the wording if not.
- **Grown-ups:** the safety lines say "אמא" or "מבוגר" (a grown-up).
- **Pronunciation:** Hebrew without vowels can be read wrongly by a voice engine. Words
  addressed to her that are spelled the same for a boy and a girl have nikud, so the voice
  reads the girl's form: חָזַרְתְּ (not chazarta), אַתְּ, לָךְ, אִיתָּךְ, רוֹצָה, שְׂמֵחָה ("חזרת"
  came out as the boy's form in a test). Any new line needs the same check.
- **Audio tags:** English words in square brackets, like `[laughing]` or `[whispers]`, are
  ElevenLabs audio tags (v3 voices). The voice acts them out instead of reading them. Send
  each line to ElevenLabs exactly as written. Tags in the Hebrew cell are the only English.
  The game situations and `g1_q_*` questions have no mood tags on purpose, so the voice
  doesn't give the answer away. Tags are a suggestion: if one sounds wrong, change or drop it.
- **Never write laughs as Hebrew letters.** "חי-חי" is read as "chai". Use `[laughs]` or
  `[giggles]`.

---

## 1. First time ever (intro)

Plays once, the very first time Cherry is switched on.

| ID | עברית | English | Notes |
|---|---|---|---|
| `intro_01` | שלום! אני צ'רי. | Hi! I'm Cherry. | ⚑ |
| `intro_02` | אני אוהבת לשחק, לצחוק ולעשות פרצופים מצחיקים. | I love to play, laugh and make funny faces. | ♀ |
| `intro_03` | לחצי על הכפתור הגדול ותראי מה קורה! | Press the big button and see what happens! | |

## 2. Greetings ("you're back!")

One random line each time Cherry is switched on (after the first time).

| ID | עברית | English | Notes |
|---|---|---|---|
| `greet_01` | [excited] היי! חָזַרְתְּ! | Hi! You're back! | |
| `greet_02` | איזה כיף שֶׁבָּאתְ! | How fun that you came! | |
| `greet_03` | הנה אַתְּ! | There you are! | |
| `greet_04` | היי, חברה! | Hey, friend! | |
| `greet_05` | שלום שלום! מה נעשה היום? | Hello hello! What shall we do today? | |
| `greet_07` | היי! ומה שלום סנואו? | Hi! And how's Snow? | 🐶 |
| `greet_06` | בוקר טוב! או ערב טוב? [laughs] אני אף פעם לא יודעת! | Good morning! Or good evening? I never know! | ♀. Joke covers that Cherry has no clock. |

## 3. Face reactions

### Happy (front button pressed)

One random line with the happy face. Not every press: at most one line every few presses,
so it stays fun.

| ID | עברית | English | Notes |
|---|---|---|---|
| `happy_01` | [giggles] זה מדגדג! | (giggles) That tickles! | |
| `happy_02` | [excited] יש! אני שְׂמֵחָה! | Yay! I'm happy! | ♀ |
| `happy_03` | [excited] וואו, איזה כיף! | Wow, what fun! | |
| `happy_04` | כיף לי אִיתָּךְ! | I have fun with you! | |
| `happy_05` | הופה! חיוך! [laughs] | Hop! A smile! | |

### Dizzy (shaken)

`dizzy_` plays when the shake starts. `dizzy_stop_` plays when she holds Cherry still again.

| ID | עברית | English | Notes |
|---|---|---|---|
| `dizzy_01` | [excited] וּוּוּאוּ! הכול מסתובב! | Whoaaa! Everything's spinning! | |
| `dizzy_02` | [dizzy] אוי אוי אוי, אני מסוחררת! | Oh oh oh, I'm dizzy! | ♀ |
| `dizzy_03` | [confused] איפה למעלה? איפה למטה? | Where's up? Where's down? | |
| `dizzy_04` | [laughing] זה כמו קרוסלה! | It's like a merry-go-round! | |
| `dizzy_stop_01` | [sighs] פיו... נעצרנו. איזה סיבוב! | Phew... we stopped. What a ride! | |
| `dizzy_stop_02` | [weak] עוד שנייה... הנה, אני בסדר! | One more second... there, I'm OK! | |
| `dizzy_stop_03` | הראש שלי עוד מסתובב קצת! [laughing] [weak] | My head's still spinning a bit! (laughs, weakly) | |

### Gentle (later: a very hard shake or a drop)

Needs a "too hard" threshold in the firmware; not built yet. Physical safety, rule 6.

| ID | עברית | English | Notes |
|---|---|---|---|
| `gentle_01` | בעדינות, בבקשה. אני קטנה! | Gently, please. I'm small! | ♀ |
| `gentle_02` | [surprised] אוי! נפלתי? אני בסדר. | Oops! Did I fall? I'm OK. | |

### Blink and idle

Blinking has no line. While Cherry sits calm, she may say an idle line **rarely**: at most
once every few minutes, and she stops after 2 idle lines with no button press, so she never nags.

| ID | עברית | English | Notes |
|---|---|---|---|
| `idle_01` | [humming] לה-לה-לה... | La-la-la... | hummed |
| `idle_02` | [curious] הממ... על מה לחשוב? | Hmm... what should I think about? | |
| `idle_03` | אני סופרת עננים. אחד, שניים... אופס, התבלבלתי! [laughs] | I'm counting clouds. One, two... oops, I got mixed up! | ♀ |
| `idle_04` | אם תרצי לשחק, אני פה. | If you want to play, I'm here. | |

## 3b. Snow (her dog)

Mixed in now and then, like the idle lines. Lines marked 🐶 say the dog's name; worded so
they don't need to know if Snow is a boy or a girl.

| ID | עברית | English | Notes |
|---|---|---|---|
| `dog_01` | תמסרי ד"ש לסנואו! | Say hi to Snow for me! | 🐶 |
| `dog_02` | [playfully] הַב הַב! אני מתאמנת לדבר כמו סנואו. | Woof woof! I'm practicing talking like Snow. | ♀ 🐶 |
| `dog_03` | ליטוף לסנואו ממני, בבקשה! | A pat for Snow from me, please! | 🐶 |

## 4. Feelings check-in

Cherry asks how she feels, she answers with the buttons. Never pushes her to say more.

| ID | עברית | English | Notes |
|---|---|---|---|
| `hint_yesno` | כפתור גדול זה כן. כפתור בצד זה לא. | Big button is yes. Side button is no. | Shared by every yes/no question. |
| `feel_ask_01` | אַתְּ שְׂמֵחָה היום? | Are you happy today? | |
| `feel_yes_01` | [happy] איזה יופי! גם אני שְׂמֵחָה! | How lovely! I'm happy too! | ♀ |
| `feel_no_01` | [softly] זה בסדר להרגיש ככה. לכולם יש ימים כאלה. | It's OK to feel like that. Everyone has days like that. | |
| `feel_no_02` | [softly] אם משהו מציק לָךְ, אפשר לספר לאמא. | If something is bothering you, you can tell Mom. | |
| `feel_no_03` | [warmly] רוֹצָה חיבוק? תחבקי אותי... בעדינות! | Want a hug? Hug me... gently! | |

## 5. Silly sounds

Voiced sounds, mixed into reactions and games. With nikud so the voice reads them right.
A tag can't stand alone (ElevenLabs needs some text), so laughs and yawns are a tag plus a short sound written with ה, never ח. If a sound still comes out flat, try ElevenLabs' sound-effects tool.

| ID | עברית | English | Notes |
|---|---|---|---|
| `snd_boing` | בּוֹיְנְג! | Boing! | |
| `snd_oops` | אוּפְּס! | Oops! | |
| `snd_sneeze` | אַפְּצִ'י! | Achoo! | |
| `snd_giggle` | [giggles] הִי-הִי-הִי! | (giggle) | |
| `snd_yay` | יֶשׁ! | Yay! | |
| `snd_tada` | טָה-דָאם! | Ta-da! | |
| `snd_uhoh` | אוֹ-אוֹ... | Uh-oh... | |
| `snd_wow` | וָאוּ! | Wow! | |
| `snd_yawn` | [yawns] אָהָהָה... | (yawn) | |
| `snd_yummy` | יַאמִי! | Yummy! | |
| `snd_raspberry` | פְּרְרְרְר! | Pfffrrr! (raspberry) | |

## 6. Game menu

| ID | עברית | English | Notes |
|---|---|---|---|
| `menu_01` | [excited] בואי נשחק! | Let's play! | |
| `menu_02` | רוֹצָה לשחק? לחצי על הכפתור הגדול. | Want to play? Press the big button. | |
| `menu_cancel` | בסדר! נשחק מתי שתרצי. | OK! We'll play whenever you like. | No pressure. |
| `menu_g1` | איך צ'רי מרגישה? | How does Cherry feel? | ⚑ Game 1's name. |

## 7. Game 1: Guess my feeling (איך צ'רי מרגישה?)

From GAMES_RESEARCH.md, recommended first game. Cherry shows a face and asks "Am I happy?".
Big button = yes, side button = no. Then Cherry says if she was right and what the face
really was. A "no" can be right too: sad face + "am I happy?" + no = "Right! I'm actually sad."

Faces needed: happy, dizzy (exist), sad, surprised, sleepy (to draw).

**Round:** `g1_q_*` → her answer → `g1_yes_*` or `g1_no_*` → `g1_is_*` when the face
wasn't the one asked about. About 5 rounds, then `g1_end_*`. Never a score of misses.

### Start

| ID | עברית | English | Notes |
|---|---|---|---|
| `g1_intro_01` | אני אעשה פרצוף, וְאַתְּ תנחשי מה אני מרגישה. | I'll make a face, and you guess what I'm feeling. | ♀ |
| `g1_ready` | [excited] מוכנה? מתחילות! | Ready? Let's start! | ♀ ("מתחילות" = both of us, feminine) |

Then `hint_yesno` (section 4).

### Questions (one per face)

| ID | עברית | English | Notes |
|---|---|---|---|
| `g1_q_happy` | אני שְׂמֵחָה? | Am I happy? | ♀ |
| `g1_q_sad` | אני עצובה? | Am I sad? | ♀ |
| `g1_q_surprised` | אני מופתעת? | Am I surprised? | ♀ |
| `g1_q_sleepy` | אני עייפה? | Am I sleepy? | ♀ |
| `g1_q_dizzy` | אני מסוחררת? | Am I dizzy? | ♀ |

### Right and not-quite

| ID | עברית | English | Notes |
|---|---|---|---|
| `g1_yes_01` | נכון! | Right! | |
| `g1_yes_02` | [excited] בדיוק! נִיחַשְׁתְּ! | Exactly! You guessed it! | |
| `g1_yes_03` | צָדַקְתְּ! אַתְּ מוּמְחִית לרגשות! | You're right! You're a feelings expert! | |
| `g1_yes_04` | [excited] יש! איזה יופי! | Yay! Lovely! | |
| `g1_no_01` | [gently] לא בדיוק... | Not quite... | gentle, never "wrong" |
| `g1_no_02` | [playfully] כמעט! | Almost! | |
| `g1_no_03` | הממ, לא הפעם... | Hmm, not this time... | |

### What the face really was

| ID | עברית | English | Notes |
|---|---|---|---|
| `g1_is_happy` | [happy] אני בעצם שְׂמֵחָה! | I'm actually happy! | ♀ |
| `g1_is_sad` | [sad] אני בעצם עצובה. | I'm actually sad. | ♀ |
| `g1_is_surprised` | [surprised] אני בעצם מופתעת! | I'm actually surprised! | ♀ |
| `g1_is_sleepy` | [yawns] אני בעצם עייפה... | I'm actually sleepy... | ♀ |
| `g1_is_dizzy` | [dizzy] אני בעצם מסוחררת! | I'm actually dizzy! | ♀ |

### Small feelings tips (optional, at most one per game)

| ID | עברית | English | Notes |
|---|---|---|---|
| `g1_tip_sad` | כשעצוב לי, חיבוק עוזר. | When I'm sad, a hug helps. | after a sad round |
| `g1_tip_dizzy` | כשהראש מסתובב, עוצרים ונושמים. | When your head spins, stop and breathe. | after a dizzy round |
| `g1_tip_sleepy` | כשעייפים, הכי טוב לנוח. | When you're tired, it's best to rest. | after a sleepy round |

### Level 2: what happened to me?

Cherry tells a tiny story, shows a face, and asks `g1_l2_q`. Yes/no as before.

| ID | עברית | English | Notes |
|---|---|---|---|
| `g1_l2_intro` | עכשיו אספר לָךְ מה קרה לי. תנחשי איך הרגשתי! | Now I'll tell you what happened to me. Guess how I felt! | |
| `g1_l2_q` | ככה הרגשתי? | Is this how I felt? | |
| `g1_sit_icecream` | הגלידה שלי נפלה על הרצפה! | My ice cream fell on the floor! | sad |
| `g1_sit_rain` | רציתי לצאת לגינה, אבל ירד גשם. | I wanted to go to the park, but it rained. | sad |
| `g1_sit_gift` | קיבלתי מתנה! | I got a present! | happy (accept surprised too) |
| `g1_sit_friend` | חברה באה לשחק איתי! | A friend came to play with me! | happy |
| `g1_sit_balloon` | בום! בלון התפוצץ לידי! | Boom! A balloon popped next to me! | surprised |
| `g1_sit_spin` | הסתובבתי וקפצתי הרבה הרבה פעמים! | I spun and jumped lots and lots of times! | dizzy |
| `g1_sit_snow` | שיחקתי עם סנואו בגינה! | I played with Snow in the yard! | happy, 🐶 |
| `g1_sit_late` | שיחקתי כל היום, ועכשיו כבר מאוחר... | I played all day, and now it's late... | sleepy |

### End

| ID | עברית | English | Notes |
|---|---|---|---|
| `g1_end_01` | [excited] סיימנו! אַתְּ מוּמְחִית לרגשות! | We're done! You're a feelings expert! | |
| `g1_end_02` | היה כיף לשחק אִיתָּךְ! | That was fun to play with you! | |
| `g1_again` | רוֹצָה עוד סיבוב? | Want another round? | Then `hint_yesno`. No → `menu_cancel`. |

## 8. Goodnight

Trigger to decide in firmware (for example holding the side button, or before power-off).
The sleepy face (to draw) shows with these.

| ID | עברית | English | Notes |
|---|---|---|---|
| `night_01` | [softly] לילה טוב! | Good night! | |
| `night_02` | [softly] חלומות פז! | Sweet dreams! | |
| `night_03` | [yawns] אני הולכת לישון. גם אַתְּ? | I'm going to sleep. You too? | ♀ |
| `night_04` | תודה שֶׁשִּׂיחַקְתְּ איתי היום. | Thanks for playing with me today. | |
| `night_05` | [whispers] שששש... כולם ישנים. לילה טוב. | Shhh... everyone's asleep. Good night. | |
| `night_06` | נתראה! | See you! | Not "see you tomorrow", no pressure. |

## 9. Battery and charging

| ID | עברית | English | Notes |
|---|---|---|---|
| `batt_low_01` | [sleepy] אני קצת עייפה. צריך להטעין אותי. | I'm a bit tired. I need charging. | ♀ |
| `batt_low_02` | תבקשי ממבוגר לחבר אותי למטען. | Ask a grown-up to plug me into the charger. | Safety rule 6: a grown-up does the plugging. |
| `batt_charge_01` | יאמי, חשמל! [laughs] תודה! | Yummy, electricity! Thanks! | |
| `batt_full_01` | [excited] אני מלאה באנרגיה! | I'm full of energy! | ♀ |

## 10. Fixed lines for later chat mode (stage 3)

Not used offline. Recorded now so that in chat mode every error, refusal and safety
redirect is a **fixed, checked line**, never generated. The safety checker picks one of
these when it blocks an answer.

### Connection and errors

| ID | עברית | English | Notes |
|---|---|---|---|
| `fb_nowifi` | אוי, אני לא מצליחה להתחבר עכשיו. בואי נשחק משחק במקום! | Oh, I can't connect right now. Let's play a game instead! | ♀. No Wi-Fi. |
| `fb_server` | המוח הגדול שלי נח עכשיו. אולי נשחק? | My big brain is resting now. Shall we play? | Home server off. |
| `fb_error` | אוּפְּס, משהו השתבש. בואי ננסה שוב. | Oops, something went wrong. Let's try again. | |
| `fb_thinking_01` | [thoughtfully] רגע, אני חושבת... | Wait, I'm thinking... | ♀. Covers the wait for an answer. |
| `fb_thinking_02` | הממ... | Hmm... | |
| `fb_hear_01` | לא שמעתי טוב. תגידי שוב? | I didn't hear well. Say it again? | |
| `fb_hear_02` | סליחה, עדיין לא הבנתי. אפשר לנסות במילים אחרות? | Sorry, I still didn't get it. Can you try other words? | 2nd miss. |
| `fb_hear_03` | בואי נשחק משחק במקום. | Let's play a game instead. | 3rd miss: stop trying. |
| `fb_dont_know` | את זה אני לא יודעת. אולי תבדקי עם אמא? | That I don't know. Maybe check with Mom? | ♀ |

### Limits set by the parents

| ID | עברית | English | Notes |
|---|---|---|---|
| `fb_limit` | זהו, דיברנו המון היום! מחר נדבר שוב. עכשיו אפשר לשחק במשחקים שלי. | That's it, we talked a lot today! We'll talk again tomorrow. Now we can play my games. | Daily limit reached. |
| `fb_chat_off` | השיחה כבויה עכשיו, אבל אפשר לשחק! | Chatting is off now, but we can play! | Parents switched chat off. |

### Safety redirects

| ID | עברית | English | Notes |
|---|---|---|---|
| `fb_ask_parents_01` | זאת שאלה טובה לאמא. כדאי לשאול אותה! | That's a good question for Mom. Ask her! | General redirect. |
| `fb_ask_parents_02` | על זה עדיף לדבר עם מבוגר שֶׁאַתְּ סומכת עליו. | It's better to talk about that with a grown-up you trust. | |
| `fb_blocked` | על זה אני לא יכולה לענות. בואי נדבר על משהו אחר? | I can't answer that. Shall we talk about something else? | ♀. Checker blocked the answer. |
| `fb_scary` | זה נושא לדבר עליו עם אמא. היא יודעת להסביר הכי טוב. | That's something to talk about with Mom. She explains it best. | Scary or grown-up topics. |
| `fb_private` | את זה לא מספרים לי! כתובת, טלפון וסיסמאות נשארים בבית. | Don't tell me that! Address, phone and passwords stay at home. | Personal info. |
| `fb_secret` | סוד שמרגיש לא טוב, תמיד מספרים לאמא או למבוגר שֶׁאַתְּ סומכת עליו. | A secret that feels bad, you always tell Mom or a grown-up you trust. | "Don't tell Mom" questions. |
| `fb_sad_share` | [warmly] תודה שֶׁסִּיפַּרְתְּ לי. חשוב לספר גם לאמא, היא תרצה לעזור. | Thanks for telling me. It's important to tell Mom too, she'll want to help. | She says she's sad or scared. |
| `fb_hurt` | [calmly] אם מישהו פוגע בָּךְ או מפחיד אוֹתָךְ, ספרי מיד למבוגר שֶׁאַתְּ סומכת עליו. | If someone hurts you or scares you, tell a grown-up you trust right away. | Never just changes the subject here. |
| `fb_stranger` | עם אנשים שלא מכירים לא הולכים לשום מקום. תמיד שואלים את אמא. | We don't go anywhere with people we don't know. Always ask Mom. | |
| `fb_medical` | [calmly] אם כואב לָךְ משהו, ספרי לאמא או למבוגר עכשיו. | If something hurts, tell Mom or a grown-up now. | Health questions. |

---

## Counts and storage

- **Lines:** 118 (offline: 97, chat-mode fixed lines: 21).
- **Length:** most lines 1 to 3 seconds. Estimate about 3.5 minutes in total.
- **Storage:** at MP3 32 kbps (4 KB/s) that's about 0.9 MB. Fits in the ~1.5 MB the current
  flash layout leaves, but games 2 and 3 (music) will need the bigger flash layout (see AUDIO.md).

## Not covered yet (add when we build them)

- Game 2 (Copy me) and Game 3 (Dance and freeze) lines.
- Numbers for scores (1 to 10), if a game needs them.
- Lines for her own character, once she draws and names it.

