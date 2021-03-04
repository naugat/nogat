import os
print("Screen 1 shutdown...")
bot1 = "screen1"
os.system('screen -X -S {} quit'.format(bot1))

print("Screen 2 shutdown...")
bot2 = "screen2"
os.system('screen -X -S {} quit'.format(bot2))

print("Screen 3 shutdown...")
bot3 = "screen3"
os.system('screen -X -S {} quit'.format(bot3))
print("Done :D")