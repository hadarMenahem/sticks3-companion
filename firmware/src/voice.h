// voice.h: plays Cherry's pre-recorded lines (MP3 files) on the speaker.
//
// Only files that are already on the device can be played: /voice/<id>.mp3 in the file area
// (uploaded from data/voice/ with "Upload Filesystem Image"). Nothing is generated or downloaded.
// The ids are the ones in SCRIPT.md, e.g. "greet_03".
//
// Playback is done a little at a time from loop(): call voiceUpdate() every frame.
#pragma once

#include <M5Unified.h>

// Speaker volume, 0..255. M5Stack warns not to go above 75% (191) on battery.
// 191 is the loudest allowed. (Was 150, too quiet on the real speaker.)
static const uint8_t VOICE_VOLUME     = 191;
static const uint8_t VOICE_VOLUME_MAX = 191;
static_assert(VOICE_VOLUME <= VOICE_VOLUME_MAX, "keep the volume under 75% on battery");

// Mounts the file area and starts the speaker. Returns false if the voice files can't be found
// (Cherry then just stays silent; the face still works).
bool voiceBegin();

// Plays one line, cutting off any line that is still playing. Returns false if the file is missing.
bool voicePlay(const char* id);

// Plays one random variant "<prefix>_01" .. "<prefix>_<count>", never the same one twice in a row.
bool voicePlayRandom(const char* prefix, int count);

// Plays one random id from a list, never the same one twice in a row.
bool voicePlayOneOf(const char* const ids[], int count);

// Keeps the speaker fed. Call once per frame.
void voiceUpdate();

// True while a line is still being spoken.
bool voiceBusy();

// Stops the current line.
void voiceStop();
