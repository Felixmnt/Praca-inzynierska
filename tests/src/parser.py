import voxpopuli as vo



voice = vo.Voice(lnag="pl")

ph=voice.to_phonemes("lalalla")

print(ph)




