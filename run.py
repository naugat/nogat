import os
print("Screen 1 running...")
bot1 = "screen1"
os.system('screen -dmS {}'.format(bot1))
os.system('screen -r {} -X stuff "python3 main.py \n"'.format(bot1))

print("Screen 2 running...")
bot2 = "screen2"
os.system('screen -dmS {}'.format(bot2))
os.system('screen -r {} -X stuff "python3 main2.py \n"'.format(bot2))

print("Screen 3 running...")
bot3 = "screen3"
os.system('screen -dmS {}'.format(bot3))
os.system('screen -r {} -X stuff "python3 main3.py \n"'.format(bot3))
print("Done :D")