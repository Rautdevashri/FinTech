def fun_transfer(senderbal,amt):
 if amt <= 0 or amt >senderbal:
  raise valueerr("invalid")
 return senderbal - amt
