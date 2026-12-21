def are_you_playing_banjo(name):
  plays = " plays banjo"
  donotplay = " does not play banjo"
  if name[0] == "r" or name[0] == "R":
    name = name + plays
  else:
    name = name + donotplay
    return name
