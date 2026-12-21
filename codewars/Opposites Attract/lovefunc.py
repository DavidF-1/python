def lovefunc( flower1, flower2 ):
  love = False
  if (flower1 % 2) == 0:
    if (flower2 % 2) != 0:
      love = True
    else:
      love = False
    elif (flower1 % 2) != 0:
      if (flower2 % 2) != 0:
        love = False
      else:
        love = True
  return love
        
