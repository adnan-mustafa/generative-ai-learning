# from pydub import AudioSegment

# input_wav = "input.wav"
# output_mp3 = "output.mp3"

# audio = AudioSegment.from_wav(input_wav)
# audio.export(output_mp3, format="mp3", bitrate="192k")
# print("Conversion complete!")
##########################################################################################
# from pydub import AudioSegment
# from pydub.effects import compress_dynamic_range, high_pass_filter

# # Load audio
# audio = AudioSegment.from_wav("input.wav")

# # 1. Cut low-end rumble/hum below 100 Hz (keeps vocals clean)
# cleaned = high_pass_filter(audio, cutoff=100)

# # 2. Compress dynamic range (boosts quiet dialogue relative to loud peaks)
# # threshold: dBFS level where compression kicks in (-25.0 is good for quiet speech)
# # ratio: how aggressively loud parts are tamed (4.0 = 4:1 compression)
# boosted = compress_dynamic_range(
#     cleaned,
#     threshold=-25.0,
#     ratio=4.0,
#     attack=5.0,
#     release=100.0
# )

# # 3. Normalize overall volume so it isn't too quiet after compression
# final_audio = boosted.normalize(headroom=1.0)

# final_audio.export("output_dialogue.mp3", format="mp3", bitrate="192k")
# print("Dialogue boosted and exported!")

##############################################################################

from pedalboard import Compressor, HighpassFilter, Limiter, Pedalboard, PeakFilter
from pedalboard.io import AudioFile
from pydub import AudioSegment

AudioSegment.from_file("input.wav").export("clean_input.wav", format="wav")

board = Pedalboard([
    HighpassFilter(cutoff_frequency_hz=100),
    PeakFilter(cutoff_frequency_hz=3000, gain_db=4.5, q=1.2),
    Compressor(threshold_db=-24, ratio=4.0, attack_ms=5, release_ms=100),
    Limiter(threshold_db=-1.0),
])

with AudioFile("clean_input.wav") as f:
    audio = f.read(f.frames)
    samplerate = f.samplerate

effected = board(audio, samplerate)

with AudioFile("temp_boosted.wav", "w", samplerate, effected.shape[0]) as f:
    f.write(effected)

AudioSegment.from_wav("temp_boosted.wav").export("output_dialogue.mp3", format="mp3", bitrate="192k")
print("Success!")