from ajay import*
from thrift import transport, protocol, server
from thrift.TMultiplexedProcessor import *
from thrift.TSerialization import *
from thrift.TRecursive import *
from thrift.protocol import TCompactProtocol
from thrift.transport import THttpClient
from akad.ttypes import *
from datetime import datetime, timedelta
from time import sleep
from threading import Thread
import tornado.ioloop
import tornado.httpclient

import sys
sys.path.append('../')
from tornado_proxy import run_proxy
from threading import Thread
import time, sys, livejson, codecs, glob, re, string, os, subprocess, traceback, platform,threading
botStart = time.time()

Owner = ["u4b19122873c9f22bebd537e42cd065d8"]
mek = ["ubc0c4d3bfde7a37626d62b669124a937","ua271332f67f10f0491687aadc1657151","ubb5b4ba9ce1b5e090e8c33f1119d71ac"]
Creator = ["u4b19122873c9f22bebd537e42cd065d8"]

settings = {
    "keyCommand": "",
    "setKey": False,
    "autoJoin": True,
    "changePicture": {},
    "changeProfileCover": {},
    "changeCover": False,
    "addBlacklist": False,
    "delBlacklist": False,
    "addAdmin": False,
    "delAdmin": False,
    "addStaff": False,
    "delStaff": False,
    "addwordbl": False,
    "delwordbl": False,
    "autoJoinTicket": True,
    "server":"VPS",
    "uploadGambar": False,
    "GroupName": ""
}
def backup():
    backup = {}
    backup["GroupName"] = GroupName
Data = livejson.File('data.json', True, False, 4)

def timeChange(secs):
    mins, secs = divmod(secs,60)
    hours, mins = divmod(mins,60)
    days, hours = divmod(hours,24)
    weeks, days = divmod(days,7)
    months, weeks = divmod(weeks,4)
    text = ""
    if months != 0: text += "%02d Bulan" % (months)
    if weeks != 0: text += " %02d Minggu" % (weeks)
    if days != 0: text += " %02d Hari" % (days)
    if hours !=  0: text +=  " %02d Jam" % (hours)
    if mins != 0: text += " %02d Menit" % (mins)
    if secs != 0: text += " %02d Detik" % (secs)
    if text[0] == " ":
        text = text[1:]
    return text

def command(text):
    pesan = text.lower()
    if settings["setKey"] == True:
        if pesan.startswith(settings["keyCommand"]):
            cmd = pesan.replace(settings["keyCommand"],"")
        else:
            cmd = "Undefined command"
    else:
        cmd = text.lower()
    return cmd

def removeCmd(cmd, text):
    key = settings["keyCommand"]
    if settings["setKey"] == False: key = ''
    rmv = len(key + cmd) + 1
    return text[rmv:]

def restartBot():
    print ("[ INFO ] BOT RESETTED")
    python = sys.executable
    os.execl(python, python, *sys.argv)

class LineBot(object):

    def __init__(self, name, authToken=None):
        self.name    = name
        self.name    = self.name+' '
        self.authToken   = authToken
        self.login(authToken)
        self.run()

    def login(self, authToken, appName='IOS\t10.21.0\tIphone XR\t14.2'):
        try:
            self.client = LINE(authToken, appName='IOS\t10.21.0\tIphone XR\t14.2')
        except Exception as error:
            traceback.print_tb(error.__traceback__)
        self.mid = self.client.getProfile().mid
        self.rname = self.client.getProfile().displayName
        self.oepoll = OEPoll(self.client)
    def run(self):
        while True:
            self.ops = self.oepoll.singleTrace(count=50)
            if self.ops != None:
                for op in self.ops:
                    try:
                    	Thread(target=self.lineBot, args=(op,)).start()
                    except Exception as error:
                        print(error)
                    self.oepoll.setRevision(op.revision)
    def lineBot(self, op):
        try:
            if op.type is None:
                pass
            else:
                if op.type == 0:
                    pass
                else :
                    print("[ {} ] {}".format(str(op.type), OpType._VALUES_TO_NAMES[op.type]))
                    
            if op.type in [11,122]:
                if op.param1 in Data["protect"]["qr"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"] and op.param2 not in Data["user"]["staff"]:
                        if self.client.getGroup(op.param1).preventedJoinByTicket == False:
                            Data["user"]["blacklist"][op.param2] = True
                            X = self.client.getGroup(op.param1)
                            X.preventedJoinByTicket = True
                            self.client.updateGroup(X)
                            
            if op.type in [11,122]:
            	if op.param3 == '1':
            		if op.param1 in Data["protect"]["GroupName"]:
            			if op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"] and op.param2 not in Data["user"]["staff"]:
            				Data["user"]["blacklist"][op.param2] = True
            				g = self.client.getGroup(op.param1)
            				D = open(op.param1 + ".txt","r")
            				name = D.read()
            				D.close()
            				self.client.kickoutFromGroup(op.param1, [op.param2])
            				time.sleep(0.0005)
            				g.name = name
            				self.client.updateGroup(g)
            				
            if op.type == 11 or op.type == 122:
            	if op.param1 in Data["protect"]["icon"].keys() \
            	and op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"] and op.param2 not in Data["user"]["staff"]:
            			if op.param3 == "2":
            				Data["user"]["blacklist"][op.param2] = True
            				group = self.client.getGroup(op.param1)
            				img = Data["protect"]["icon"][op.param1]
            				path = "image/{}".format(img)
            				self.client.kickoutFromGroup(op.param1, [op.param2])
            				time.sleep(0.0005)
            				print(path)
            				self.client.updateGroupPicture(op.param1, path)
            				
            if op.type == 13 or op.type == 124:
                if self.mid in op.param3 and self.mid in Data["user"]["bots"]:
                    if op.param2 in Owner or op.param2 in Data["user"]["bots"]:
                    	self.client.acceptGroupInvitation(op.param1)
                    	time.sleep(0.0005)
                        
            if op.type == 11 or op.type == 122:
            	if op.param1 in Data["protect"]["icon"].keys() \
            	and op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"] and op.param2 not in Data["user"]["staff"]:
            			if op.param3 == "2":
            				Data["user"]["blacklist"][op.param2] = True
            				group = self.client.getGroup(op.param1)
            				img = Data["protect"]["icon"][op.param1]
            				path = "image/{}".format(img)
            				self.client.kickoutFromGroup(op.param1, [op.param2])
            				time.sleep(0.0005)
            				print(path)
            				self.client.updateGroupPicture(op.param1, path)
                 
            if op.type == 13 or op.type == 124:
            	if op.param1 in Data["protect"]["invite"]:
            		if op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"] and op.param2 not in Data["user"]["staff"]:
                				Data["user"]["blacklist"][op.param2] = True
                				group = self.client.getGroup(op.param1)
                				inv1 = op.param3.replace('\x1e',',')
                				inv2 = inv1.split(',')
                				for target in inv2:
                					self.client.cancelGroupInvitation(op.param1,[target])
                					time.sleep(0.0005)
                					self.client.kickoutFromGroup(op.param1,[op.param2])
                					time.sleep(0.0005)
            
            if op.type == 17 or op.type == 130:
                if op.param1 in Data["protect"]["join"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"] and op.param2 not in Data["user"]["staff"]:
                    	Data["user"]["blacklist"][op.param2] = True
                    	self.client.kickoutFromGroup(op.param1, [op.param2])
                    	time.sleep(0.0005)
            
            if op.type in [55,17,130]:
            	if op.param2 in Data["user"]["blacklist"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"]:
                    	self.client.kickoutFromGroup(op.param1, [op.param2])
                    	time.sleep(0.0005)
                			
                    	
            	if op.param2 in Data["user"]["wordbl"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"]:
                    	self.client.kickoutFromGroup(op.param1, [op.param2])
                    	time.sleep(0.0005)
                    	self.client.sendMessage(op.param1,"WordBlacklist user detected")
            
            if op.type == 19 or op.type == 133:
                if op.param1 in Data["protect"]["kick"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["staff"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"]:
                        Data["user"]["blacklist"][op.param2] = True
                        self.client.kickoutFromGroup(op.param1, [op.param2])
                        time.sleep(0.0005)

                if op.param3 in Owner:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"]:
                    	Data["user"]["wordbl"][op.param2] = True
                    	self.client.acceptGroupInvitation(op.param1)
                    	time.sleep(0.0005)
                    	self.client.kickoutFromGroup(op.param1, [op.param2])
                    	time.sleep(0.0005)
                    	self.client.findAndAddContactsByMid(op.param3)
                    	self.client.inviteIntoGroup(op.param1, [op.param3])
                    	time.sleep(0.0005)
                    	
                if op.param3 in Data["user"]["bots"] or op.param3 in Data["user"]["admin"] or op.param2 in Data["user"]["antijs"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"]:
                    	Data["user"]["wordbl"][op.param2] = True
                    	self.client.kickoutFromGroup(op.param1, [op.param2])
                    	time.sleep(0.0005)
                    	self.client.findAndAddContactsByMid(op.param3)
                    	self.client.inviteIntoGroup(op.param1, [op.param3])
                    	time.sleep(0.0005)
                        
                				
            if op.type == 32 or op.type == 126:
                if op.param1 in Data["protect"]["cancel"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["admin"] and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"]and op.param2 not in Data["user"]["staff"]:
                        if op.param3 not in Data["user"]["blacklist"]:
                            Data["user"]["blacklist"][op.param2] = True
                            self.client.kickoutFromGroup(op.param1,[op.param2])
                            time.sleep(0.0005)
                            self.client.findAndAddContactsByMid(op.param3)
                            self.client.inviteIntoGroup(op.param1,[op.param3])
                            time.sleep(0.0005)
                            
                if op.param3 in Owner or op.param3 in Data["user"]["bots"] or op.param3 in Data["user"]["admin"] or op.param2 in Data["user"]["antijs"]:
                    if op.param2 not in Owner and op.param2 not in Data["user"]["antijs"] and op.param2 not in Data["user"]["bots"]:
                        Data["user"]["wordbl"][op.param2] = True
                        self.client.kickoutFromGroup(op.param1,[op.param2])
                        time.sleep(0.0005)
                        self.client.findAndAddContactsByMid(op.param3)
                        self.client.inviteIntoGroup(op.param1,[op.param3])
                        time.sleep(0.0005)
            
            if op.type in [26]:
                msg = op.message
                text = msg.text
                msg_id = msg.id
                receiver = msg.to
                sender = msg._from
                if msg.toType == 0 or msg.toType == 1 or msg.toType == 2:
                    if msg.toType == 0:
                        if sender != self.client.profile.mid:
                            to = sender
                        else:
                            to = receiver
                    elif msg.toType == 1:
                        to = receiver
                    elif msg.toType == 2:
                        to = receiver
                    if msg.contentType == 0:
                        if text is None:
                            return
                        else:
                            cmd = command(text)
                            commandM = command(text)
                            commandM = commandM.strip()
                        for cmd in commandM.split(' & '):
                            if cmd == self.name + "menu":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    try:
                                        Group = self.client.getGroup(msg.to)
                                        timeNow = time.time()
                                        runtime = timeNow - botStart
                                        runtime = timeChange(runtime)
                                        ret_ = "     ᴍᴇɴᴜ ᴘʀᴏᴛᴇᴄᴛɪᴏɴs ᴠ.11\n"
                                        ret_ += "\n"
                                        ret_ += "Protall On/Off\n"
                                        ret_ += "gat Protkick On/Off\n"
                                        ret_ += "gat Protinvite On/Off\n"
                                        ret_ += "gat Protcancel On/Off\n"
                                        ret_ += "gat Protjoin On/Off\n"
                                        ret_ += "gat Proticon On/Off\n"
                                        ret_ += "gat Protname On/Off\n"
                                        ret_ += "gat Clearban\n"
                                        ret_ += "gat Banned On/Off\n"
                                        ret_ += "gat Unbanned On/Off\n"
                                        ret_ += "gat Unword On/Off\n"
                                        ret_ += "gat Admin On/Off\n"
                                        ret_ += "gat Unadmin On/Off\n"
                                        ret_ += "gat Staff On/Off\n"
                                        ret_ += "gat Unstaff On/Off\n"
                                        ret_ += "gat Addadmin [@]\n"
                                        ret_ += "gat Addstaff [@]\n"
                                        ret_ += "gat Deladmin [@]\n"
                                        ret_ += "gat Delstaff [@]\n"
                                        ret_ += "gat Addbots [@]\n"
                                        ret_ += "gat Addantijs [@]\n"
                                        ret_ += "gat Delbots [@]\n"
                                        ret_ += "gat Delantijs [@]\n"
                                        ret_ += "gat Kill [@]\n"
                                        ret_ += "gat Kick [@]\n"
                                        ret_ += "gat Reset\n"
                                        ret_ += "gat Resetadmin\n"
                                        ret_ += "gat Resetstaff\n"
                                        ret_ += "gat Grouplist\n"
                                        ret_ += "gat Botlist\n"
                                        ret_ += "gat Antijslist\n"
                                        ret_ += "gat Alist\n"
                                        ret_ += "gat Slist\n"
                                        ret_ += "\n           ɢʀᴏᴜᴘ : {}".format(Group.name)
                                        if msg.to in Data["protect"]["kick"]:ret_ += "\n┈─➤[ √ ] ᴘʀᴏᴛ ᴋɪᴄᴋ"
                                        else:ret_ += "\n┈─➤[ × ] ᴘʀᴏᴛ ᴋɪᴄᴋ"
                                        if msg.to in Data["protect"]["invite"]:ret_ += "\n┈─➤[ √ ] ᴘʀᴏᴛ ɪɴᴠɪᴛᴇ"
                                        else:ret_ += "\n┈─➤[ × ] ᴘʀᴏᴛ ɪɴᴠɪᴛᴇ"
                                        if msg.to in Data["protect"]["join"]:ret_ += "\n┈─➤[ √ ] ᴘʀᴏᴛ ᴊᴏɪɴ"
                                        else:ret_ += "\n┈─➤[ × ] ᴘʀᴏᴛ ᴊᴏɪɴ"
                                        if msg.to in Data["protect"]["cancel"]:ret_ += "\n┈─➤[ √ ] ᴘʀᴏᴛ ᴄᴀɴᴄᴇʟ"
                                        else:ret_ += "\n┈─➤[ × ] ᴘʀᴏᴛ ᴄᴀɴᴄᴇʟ"
                                        if msg.to in Data["protect"]["qr"]:ret_ += "\n┈─➤[ √ ] ᴘʀᴏᴛ ϙʀ"
                                        else:ret_ += "\n┈─➤[ × ] ᴘʀᴏᴛ ϙʀ"
                                        if msg.to in Data["protect"]["GroupName"]:ret_ += "\n┈─➤[ √ ] ɴᴀᴍᴇ ɢʀᴏᴜᴘ"
                                        else:ret_ += "\n┈─➤[ × ] ɴᴀᴍᴇ ɢʀᴏᴜᴘ"
                                        if msg.to in Data["protect"]["icon"]:ret_ += "\n┈─➤[ √ ] ᴘʀᴏᴛ ɪᴄᴏɴ"
                                        else:ret_ += "\n┈─➤[ × ] ᴘʀᴏᴛ ɪᴄᴏɴ"
                                        if settings["autoJoin"] == True:ret_ += "\n┈─➤[ √ ] ᴀᴜᴛᴏ ᴊᴏɪɴ"
                                        else:ret_ += "\n╠══[ × ] ᴀᴜᴛᴏ ᴊᴏɪɴ"
                                        if settings["addBlacklist"] == True:ret_ += "\n┈─➤[ √ ] ᴀᴅᴅ ʙʟᴀᴄᴋʟɪsᴛ"
                                        else:ret_ += "\n┈─➤[ × ] ᴀᴅᴅ ʙʟᴀᴄᴋʟɪsᴛ"
                                        if settings["delBlacklist"] == True:ret_ += "\n┈─➤[ √ ] ᴅᴇʟ ʙʟᴀᴄᴋʟɪsᴛ"
                                        else:ret_ += "\n┈─➤[ × ] ᴅᴇʟ ʙʟᴀᴄᴋʟɪsᴛ"
                                        ret_ += "\nRuntime : {}".format(str(runtime))
                                        self.client.sendReplyMessage(msg.id, to, str(ret_))
                                    except Exception as error:
                                        traceback.print_tb(error.__traceback__)
                                        
                            elif cmd == self.name + "grouplist":
                                if sender in Owner:
                                    gid = self.client.getGroupIdsJoined()
                                    sd = self.client.getGroups(gid)
                                    ret = "ɢʀᴏᴜᴘ ʟɪsᴛ ᴘʀᴏᴛᴇᴄᴛɪᴏɴs ᴠ.11"
                                    no = 0
                                    total = len(gid)
                                    cd = "\n ᴛᴏᴛᴀʟ {} ɢʀᴏᴜᴘs ".format(total)
                                    cd += "\n           -=> ʀᴇᴍᴏᴛᴇ"
                                    cd += "\n {}ɢɪɴғᴏ                  「ɴᴜᴍ」".format(str(self.name))
                                    cd += "\n {}ᴍᴇᴍʙᴇʀs          「ɴᴜᴍ」".format(str(self.name))
                                    cd += "\n {}rᴋɪᴄᴋ   「ɴᴜᴍ」 「ɴᴇᴍ」".format(str(self.name))
                                    cd += "\n {}ᴏᴘᴇɴϙʀ ᴛᴏ         「ɴᴜᴍ」".format(str(self.name))
                                    cd += "\n {}ᴄʟᴏsᴇϙʀ ᴛᴏ        「ɴᴜᴍ」".format(str(self.name))
                                    cd += "\n {}ʟᴇᴀᴠᴇ                「ɴᴜᴍ」".format(str(self.name))
                                    cd += "\n {}ɪɴᴠɪᴛᴇ ᴛᴏ            「ɴᴜᴍ」".format(str(self.name))
                                    cd += "\n          -=> ɴᴏᴛᴇ:"
                                    cd += "\n   「ɴᴜᴍ」 = ɢʀᴏᴜᴘ"
                                    cd += "\n   「ɴᴇᴍ」 = ᴍᴇᴍʙᴇʀ"
                                    for G in sd:
                                        member = len(G.members)
                                        no += 1
                                        ret += "\n {}. {} | {}".format(no, G.name[0:20], member)
                                    ret += cd
                                    k = len(ret)//10000
                                    for aa in range(k+1):
                                        self.client.sendMessage(to, "{}".format(ret[aa*10000 : (aa+1)*10000]))
                            elif cmd == self.name + 'restart' and sender in Owner:
                                self.client.sendReplyMessage(msg.id, to, "[ Restart ]\nType: Restart Program\nRestarting...")
                                self.client.sendReplyMessage(msg.id, to, "[ Restart ]\nPlease wait...")
                                restartBot()
                            elif "rechat" in cmd:
                                if sender in Owner:
                                    self.client.removeAllMessages(to)
                                    self.client.sendReplyMessage(msg.id, to, "Remove all message success.")
                            elif self.name + "changename" in cmd and sender in Owner:
                                change = removeCmd(self.name + "changename", text)
                                client = self.client.getProfile()
                                client.displayName = change
                                self.client.updateProfile(client)
                                self.client.sendReplyMessage(msg.id, to, "Success\nChange to: {}".format(str(change)))
                            elif cmd == self.name + "changecover" and sender in Owner:
                                settings["changeCover"] = True
                                self.client.sendReplyMessage(msg.id, to,"Send Picture..")
                            elif cmd == self.name + "changepicture" and sender in Owner:
                                settings["changePicture"][self.mid] = True
                                self.client.sendReplyMessage(msg.id, to,"Send Picture..")
                            elif cmd == "hi":
                                if sender in Owner:
                                    if msg.to in Data["protect"]["qr"]:msgs = ""
                                    else:Data["protect"]["qr"][msg.to] = True
                                    if msg.to in Data["protect"]["kick"]:msgs = ""
                                    else:Data["protect"]["kick"][msg.to] = True
                                    if msg.to in Data["protect"]["invite"]:msgs = ""
                                    else:Data["protect"]["invite"][msg.to] = True
                                    if msg.to in Data["protect"]["join"]:msgs = ""
                                    else:Data["protect"]["join"][msg.to] = True
                                    if msg.to in Data["protect"]["cancel"]:msgs = "On 200 OK!"
                                    else:Data["protect"]["cancel"][msg.to] = True;msgs = "Hi! 200 OK!"
                                    self.client.sendReplyMessage(msg.id, msg.to, "「 Respons 」\n" + msgs)
                            elif cmd == "respon":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    icon = 'https://os.line.naver.jp/os/p/'+sender
                                    name = self.client.getContact(sender).displayName
                                    data = {
                                        'MSG_SENDER_ICON': icon,
                                        'MSG_SENDER_NAME': name
                                    }
                                    self.client.sendReplyMessage(msg.id, to, self.rname + " On!", data)
                            elif cmd == self.name + "runtime":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    timeNow = time.time()
                                    runtime = timeNow - botStart
                                    runtime = timeChange(runtime)
                                    self.client.sendReplyMessage(msg.id, to, "Active {}".format(str(runtime)))
                                    
                            elif cmd in Data["badword"]:
                            	if msg._from not in Owner and Data["user"]["admin"]:
                            		self.client.kickoutFromGroup(msg.to, [msg._from])
                            		
                            elif cmd == "status" and sender in Owner:
                                try:self.client.inviteIntoGroup(to, ["u3b07c57b6239e5216aa4c7a02687c86d"]);reqInvite = "OK"
                                except:reqInvite = "NOT"
                                try:self.client.kickoutFromGroup(to, ["u1cef5d9f20f0390e49b5a3b96eee3b01"]);reqKick = "OK"
                                except:reqKick = "NOT"
                                if reqInvite == "OK":resInvite = "Normal"
                                else:resInvite = "Limit"
                                if reqKick == "OK":resKick = "Normal"
                                else:resKick = "Limit"
                                self.client.sendReplyMessage(msg.id, to, "Status:\nKick : {} \nInvite : {}".format(resKick,resInvite))
            		
                            elif cmd == "speed":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    no = time.time()
                                    self.client.sendMessage("u3b07c57b6239e5216aa4c7a02687c86d",":V")
                                    elapsed_time = time.time() - no
                                    self.client.sendReplyMessage(msg.id, to, "%s" % (elapsed_time))
                            elif cmd == "sprespon":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    get_profile_time_start = time.time()
                                    get_profile = self.client.getProfile()
                                    get_profile_time = time.time() - get_profile_time_start
                                    get_group_time_start = time.time()
                                    get_group = self.client.getGroupIdsJoined()
                                    get_group_time = time.time() - get_group_time_start
                                    get_contact_time_start = time.time()
                                    get_contact = self.client.getContact()
                                    get_contact_time = time.time() - get_contact_time_start
                                    send_message_time_start = time.time()
                                    send_message = self.client.sendMessage()
                                    send_message_time = time.time() - send_message_time_start
                                    self.client.sendReplyMessage(msg.id, msg.to, "--==>> Respon Speed <<==--\n\n - Get Profile\n   %s\n - Get Contact\n   %s\n - Get Group\n   %s\n - Send Message\n   %s" % (get_profile_time,get_contact_time,get_group_time,send_message_time))
                            elif self.name + "enable protect" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    spl = removeCmd(self.name + "enable protect",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["qr"]:msgs = ""
                                        else:Data["protect"]["qr"][msg.to] = True
                                        if msg.to in Data["protect"]["kick"]:msgs = ""
                                        else:Data["protect"]["kick"][msg.to] = True
                                        if msg.to in Data["protect"]["invite"]:msgs = ""
                                        else:Data["protect"]["invite"][msg.to] = True
                                        if msg.to in Data["protect"]["join"]:msgs = ""
                                        else:Data["protect"]["join"][msg.to] = True
                                        if msg.to in Data["protect"]["GroupName"]:msgs = ""
                                        else:Data["protect"]["GroupName"][msg.to] = True
                                        if msg.to in Data["protect"]["cancel"]:
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Enable protections On\nGroup : " +str(ginfo.name)
                                        else:
                                            Data["protect"]["cancel"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Enable Protections To On!\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg.id, msg.to, "--==>> Enable Protect <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["qr"]:del Data["protect"]["qr"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["kick"]:del Data["protect"]["kick"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["invite"]:del Data["protect"]["invite"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["join"]:del Data["protect"]["join"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["GroupName"]:del Data["protect"]["GroupName"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["icon"]:del Data["protect"]["icon"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["cancel"]:
                                            del Data["protect"]["cancel"][msg.to]
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Enable Protections to off!\nGroup : " +str(ginfo.name)
                                        else:
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Enable Protections already off\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg.id, msg.to, "--==>> Enable Protections <<==--\n" + msgs)
                                        
                            elif "protall" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd("protall",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["qr"]:msgs = ""
                                        else:Data["protect"]["qr"][msg.to] = True
                                        if msg.to in Data["protect"]["kick"]:msgs = ""
                                        else:Data["protect"]["kick"][msg.to] = True
                                        if msg.to in Data["protect"]["invite"]:msgs = ""
                                        else:Data["protect"]["invite"][msg.to] = True
                                        if msg.to in Data["protect"]["cancel"]:
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Protections On\nGroup : " +str(ginfo.name)
                                        else:
                                            Data["protect"]["cancel"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Protections To On!\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg.id, msg.to, "--==>>Protections <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["qr"]:del Data["protect"]["qr"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["kick"]:del Data["protect"]["kick"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["invite"]:del Data["protect"]["invite"][msg.to]
                                        else:msgs = ""
                                        if msg.to in Data["protect"]["cancel"]:
                                            del Data["protect"]["cancel"][msg.to]
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Protections to off!\nGroup : " +str(ginfo.name)
                                        else:
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "Protections already off\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg.id, msg.to, "--==>> Protections <<==--\n" + msgs)
                            elif self.name + "protkick" in cmd:
                                 if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd(self.name + "protkick",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["kick"]:
                                            msgs = "prot Kick already on!"
                                        else:
                                            Data["protect"]["kick"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Kick Actived\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Kick <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["kick"]:
                                            del Data["protect"]["kick"][msg.to]
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Kick Deactived\nGroup : " +str(ginfo.name)
                                        else:
                                            msgs = "prot Kick already off"
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Kick <<==--\n" + msgs)
                            elif self.name + "protcancel" in cmd:
                                 if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd(self.name + "protcancel",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["cancel"]:
                                            msgs = "prot Cancel already on!"
                                        else:
                                            Data["protect"]["cancel"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Cancel Actived\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Cancel <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["cancel"]:
                                            del Data["protect"]["cancel"][msg.to]
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Cancel Deactived\nGroup : " +str(ginfo.name)
                                        else:
                                            msgs = "prot Cancel already off"
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Cancel <<==--\n" + msgs)
                                        
                            elif self.name + "protqr" in cmd:
                                 if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd(self.name + "protqr",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["qr"]:
                                            msgs = "prot Qr already on!"
                                        else:
                                            Data["protect"]["qr"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Qr Actived\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Qr <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["qr"]:
                                            del Data["protect"]["qr"][msg.to]
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Qr Deactived\nGroup : " +str(ginfo.name)
                                        else:
                                            msgs = "prot Qr already off"
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Qr <<==--\n" + msgs)
                            elif self.name + "protname" in cmd:
                                 if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd(self.name + "protname",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["GroupName"]:
                                        	wow = self.client.getGroup(msg.to)
                                        	s = open(msg.to + '.txt',"w")
                                        	s.write(wow.name)
                                        	s.close()
                                        	msgs = "prot Name already on!"
                                        else:
                                            Data["protect"]["GroupName"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = " prot Name Actived\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prott Name <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["GroupName"]:
                                        	os.remove(msg.to + ".txt")
                                        	del Data["protect"]["GroupName"][msg.to]
                                        	ginfo = self.client.getGroup(msg.to)
                                        	msgs = "prot Name Deactived\nGroup : " +str(ginfo.name)
                                        else:
                                            msgs = "prot Name already off"
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Name <<==--\n" + msgs)
                            elif self.name + "protinvite" in cmd:
                                 if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd(self.name + "protinvite",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["invite"]:
                                            msgs = "prot Invite already on!"
                                        else:
                                            Data["protect"]["invite"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Invite Actived\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Invite <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["invite"]:
                                            del Data["protect"]["invite"][msg.to]
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Invite Deactived\nGroup : " +str(ginfo.name)
                                        else:
                                            msgs = "prot Invite already off"
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Invite <<==--\n" + msgs)
                            elif self.name + "protjoin" in cmd:
                                 if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd(self.name + "protjoin",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["join"]:
                                            msgs = "prot Join already on!"
                                        else:
                                            Data["protect"]["join"][msg.to] = True
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Join Actived\nGroup : " +str(ginfo.name)
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Join <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["join"]:
                                            del Data["protect"]["join"][msg.to]
                                            ginfo = self.client.getGroup(msg.to)
                                            msgs = "prot Join Deactived\nGroup : " +str(ginfo.name)
                                        else:
                                            msgs = "prot Join already off"
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Join <<==--\n" + msgs)
                            elif self.name + "proticon" in cmd:
                                 if sender in Owner or sender in Data["user"]["admin"] or sender in Data["user"]["staff"]:
                                    spl = removeCmd(self.name + "proticon",text)
                                    if spl == 'on':
                                        if msg.to in Data["protect"]["icon"]:
                                            msgs = "prot Icon already on!"
                                        else:
                                        	group = self.client.getGroup(msg.to)
                                        	if settings["server"] == "VPS":
                                        		url = "http://dl.profile.line-cdn.net/{}".format(group.pictureStatus)
                                        		print(url)
                                        		self.client.downloadFileURL(url, saveAs="image/{}.jpg".format(group.id))
                                        		Data["protect"]["icon"][msg.to] = "{}.jpg".format(group.id)
                                        	else:
                                        		msgs = "prot Icon Actived\nGroup : " +str(ginfo.name)
                                        		self.client.sendReplyMessage(msg_id, to, "--==>> prot Icon <<==--\n" + msgs)
                                    elif spl == 'off':
                                        if msg.to in Data["protect"]["icon"]:
                                        	del Data["protect"]["icon"][msg.to]
                                        	ginfo = self.client.getGroup(msg.to)
                                        	msgs = "prot Icon Deactived\nGroup : " +str(ginfo.name)
                                        else:
                                            msgs = "prot Icon already off"
                                        self.client.sendReplyMessage(msg_id, to, "--==>> prot Icon <<==--\n" + msgs)
                            elif self.name + "banned" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    spl = removeCmd(self.name + "banned",text)
                                    if spl == 'on':
                                        if settings["addBlacklist"] == True:
                                            msgs = "Banned Contact already on!."
                                        else:
                                            settings["addBlacklist"] = True
                                            msgs = "Kirim Contact untuk di Blacklist!"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["addBlacklist"] == True:
                                            settings["addBlacklist"] = False
                                            msgs = "Banned Contact Deactived"
                                        else:
                                            msgs = "Banned Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                            elif self.name + "unbanned" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    spl = removeCmd(self.name + "unbanned",text)
                                    if spl == 'on':
                                        if settings["delBlacklist"] == True:
                                            msgs = "Unbanned Contact already on!."
                                        else:
                                            settings["delBlacklist"] = True
                                            msgs = "Kirim Contact untuk di Unban!"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["delBlacklist"] == True:
                                            settings["delBlacklist"] = False
                                            msgs = "Unban Contact Deactived"
                                        else:
                                            msgs = "Unbanned Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                                        
                            elif self.name + "wordban" in cmd:
                                if sender in Creator:
                                    spl = removeCmd(self.name + "wordban",text)
                                    if spl == 'on':
                                        if settings["addwordbl"] == True:
                                            msgs = "WordBanned Contact already on!."
                                        else:
                                            settings["addwordbl"] = True
                                            msgs = "Kirim Contact untuk di Blacklist!"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["addwordbl"] == True:
                                            settings["addwordbl"] = False
                                            msgs = "WordBanned Contact Deactived"
                                        else:
                                            msgs = "WordBanned Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                                        
                            elif self.name + "unword" in cmd:
                                if sender in Creator:
                                    spl = removeCmd(self.name + "unword",text)
                                    if spl == 'on':
                                        if settings["delwordbl"] == True:
                                            msgs = "UnWordbanned Contact already on!."
                                        else:
                                            settings["delwordbl"] = True
                                            msgs = "Kirim Contact untuk di UnWordban!"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["delwordbl"] == True:
                                            settings["delwordbl"] = False
                                            msgs = "UnWordban Contact Deactived"
                                        else:
                                            msgs = "UnWordbanned Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                                        
                            elif self.name + "admin" in cmd:
                                if sender in Creator:
                                    spl = removeCmd(self.name + "admin",text)
                                    if spl == 'on':
                                        if settings["addAdmin"] == True:
                                            msgs = "Admin Contact already on!."
                                        else:
                                            settings["addAdmin"] = True
                                            msgs = "Kirim Contact untuk di Admin"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["addAdmin"] == True:
                                            settings["addAdmin"] = False
                                            msgs = "Admin Contact Deactived"
                                        else:
                                            msgs = "Admin Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                                        
                            elif self.name + "unadmin" in cmd:
                                if sender in Creator:
                                    spl = removeCmd(self.name + "unadmin",text)
                                    if spl == 'on':
                                        if settings["delAdmin"] == True:
                                            msgs = "Admin Contact already on!."
                                        else:
                                            settings["delAdmin"] = True
                                            msgs = "Kirim Contact untuk di Admin!"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["delAdmin"] == True:
                                            settings["delAdmin"] = False
                                            msgs = "Admin Contact Deactived"
                                        else:
                                            msgs = "Admin Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                                        
#-
                            elif self.name + "staff" in cmd:
                                if sender in Creator:
                                    spl = removeCmd(self.name + "staff",text)
                                    if spl == 'on':
                                        if settings["addStaff"] == True:
                                            msgs = "Staff Contact already on!."
                                        else:
                                            settings["addStaff"] = True
                                            msgs = "Kirim Contact untuk di Staff"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["addStaff"] == True:
                                            settings["addStaff"] = False
                                            msgs = "Staff Contact Deactived"
                                        else:
                                            msgs = "Staff Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                                        
                            elif self.name + "unstaff" in cmd:
                                if sender in Creator:
                                    spl = removeCmd(self.name + "unstaff",text)
                                    if spl == 'on':
                                        if settings["delStaff"] == True:
                                            msgs = "Staff Contact already on!."
                                        else:
                                            settings["delStaff"] = True
                                            msgs = "Kirim Contact untuk di Staff"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["delStaff"] == True:
                                            settings["delStaff"] = False
                                            msgs = "Staff Contact Deactived"
                                        else:
                                            msgs = "Staff Contact already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                                        
                            elif self.name + "autojointicket" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    spl = removeCmd(self.name + "autojointicket",text)
                                    if spl == 'on':
                                        if settings["autoJoinTicket"] == True:
                                            msgs = "Auto Join Ticket already on!."
                                        else:
                                            settings["autoJoinTicket"] = True
                                            msgs = "Auto Join Ticket Actived"
                                        self.client.sendReplyMessage(msg.id, to, "「 Actived 」\n" + msgs)
                                    elif spl == 'off':
                                        if settings["autoJoinTicket"] == True:
                                            settings["autoJoinTicket"] = False
                                            msgs = "Auto Join Ticket Deactived"
                                        else:
                                            msgs = "Auto Join Ticket already off"
                                        self.client.sendReplyMessage(msg.id, to, "「 Deactived 」\n" + msgs)
                            elif self.name + "addadmin" in cmd:
                                if sender in Owner:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target in Data["user"]["admin"]:
                                            self.client.sendMessage(msg.to, "Already in Admin List")
                                        else:
                                            try:
                                                Data["user"]["admin"][target] = True
                                                self.client.sendMessage(msg.to, "Added to Admin")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "deladmin" in cmd:
                                if sender in Owner:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target not in Data["user"]["admin"]:
                                            self.client.sendMessage(msg.to, "Not Admin")
                                        else:
                                            try:
                                                del Data["user"]["admin"][target]
                                                self.client.sendMessage(msg.to, "Remove from Admin List")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                                                
                            elif self.name + "addstaff" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target in Data["user"]["staff"]:
                                            self.client.sendMessage(msg.to, "Already in Admin List")
                                        else:
                                            try:
                                                Data["user"]["staff"][target] = True
                                                self.client.sendMessage(msg.to, "Added to Staff")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "delstaff" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target not in Data["user"]["staff"]:
                                            self.client.sendMessage(msg.to, "Not Staff")
                                        else:
                                            try:
                                                del Data["user"]["staff"][target]
                                                self.client.sendMessage(msg.to, "Remove from Staff List")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "addantijs" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target in Data["user"]["antijs"]:
                                            self.client.sendMessage(msg.to, "Already in staff list")
                                        else:
                                            try:
                                                Data["user"]["antijs"][target] = True
                                                self.client.sendMessage(msg.to, "AntiJs added")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "delantijs" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target not in Data["user"]["antijs"]:
                                            self.client.sendMessage(msg.to, "AntiJs is empty")
                                        else:
                                            try:
                                                del Data["user"]["antijs"][target]
                                                self.client.sendMessage(msg.to, "Remove from AntiJs list")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "addbots" in cmd:
                                if sender in Owner:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target in Data["user"]["bots"]:
                                            self.client.sendMessage(msg.to, "Already in Bot List")
                                        else:
                                            try:
                                                Data["user"]["bots"][target] = True
                                                self.client.sendMessage(msg.to, "Added to Bot List")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "delbots" in cmd:
                                if sender in Owner:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target not in Data["user"]["bots"]:
                                            self.client.sendMessage(msg.to, "Not Bots")
                                        else:
                                            try:
                                                del Data["user"]["bots"][target]
                                                self.client.sendMessage(msg.to, "Remove from Bot List")
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif cmd == self.name + "alist":
                                if sender in Owner:
                                    if Data["user"]["admin"] == {}:
                                        self.client.sendMessage(msg.to,"List Admin is empty")
                                    else:
                                        mc = "--==>> List of Admin <<=--\n"
                                        num=1
                                        contacts = self.client.getContacts(Data["user"]["admin"])
                                        for mi_d in contacts:
                                            mc+="\n%i. %s" % (num, mi_d.displayName)
                                            num=(num+1)
                                        mc+="\n\n Total %i Admin " % len(contacts)
                                        self.client.sendMessage(msg.to, mc)
                            elif cmd == self.name + "slist":
                                if sender in Owner:
                                    if Data["user"]["staff"] == {}:
                                        self.client.sendMessage(msg.to,"List Staff is empty")
                                    else:
                                        mc = "--==>> List of Staff <<=--\n"
                                        num=1
                                        contacts = self.client.getContacts(Data["user"]["staff"])
                                        for mi_d in contacts:
                                            mc+="\n%i. %s" % (num, mi_d.displayName)
                                            num=(num+1)
                                        mc+="\n\n Total %i Admin " % len(contacts)
                                        self.client.sendMessage(msg.to, mc)
                            elif cmd == self.name + "botlist":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    if Data["user"]["bots"] == {}:
                                        self.client.sendMessage(msg.to,"Bot List is empty")
                                    else:
                                        mc = "--==>> List of Bots <<=--\n"
                                        num=1
                                        contacts = self.client.getContacts(Data["user"]["bots"])
                                        for mi_d in contacts:
                                            mc+="\n%i. %s" % (num, mi_d.displayName)
                                            num=(num+1)
                                        mc+="\n\n Total %i Bots " % len(contacts)
                                        self.client.sendMessage(msg.to, mc)
                            elif cmd == self.name + "antijslist":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    if Data["user"]["antijs"] == {}:
                                        self.client.sendMessage(msg.to,"AntiJs list is empty")
                                    else:
                                        mc = "--==>> List of AntiJs <<=--\n"
                                        num=1
                                        contacts = self.client.getContacts(Data["user"]["antijs"])
                                        for mi_d in contacts:
                                            mc+="\n%i. %s" % (num, mi_d.displayName)
                                            num=(num+1)
                                        mc+="\n\n Total %i AntiJs " % len(contacts)
                                        self.client.sendMessage(msg.to, mc)
                            elif cmd == self.name + "banlist":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    if Data["user"]["blacklist"] == {}:
                                        self.client.sendMessage(msg.to,"Blacklist empty")
                                    else:
                                        mc = "--==>> List of Blacklist <<=--\n"
                                        num=1
                                        contacts = self.client.getContacts(Data["user"]["blacklist"])
                                        for mi_d in contacts:
                                            mc+="\n%i. %s" % (num, mi_d.displayName)
                                            num=(num+1)
                                        mc+="\n\n Total %i Blacklist " % len(contacts)
                                        self.client.sendMessage(msg.to, mc)
                            elif cmd == self.name + "clearban":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    Data["user"]["blacklist"] = {}
                                self.client.sendReplyMessage(msg.id, msg.to, "[ Blacklist ]\nSuccess clear blacklist!")
                                
                            elif cmd == self.name + "resetadmin":
                                if sender in Owner:
                                    Data["user"]["admin"] = {}
                                self.client.sendReplyMessage(msg.id, msg.to, "[ Admin list ]\nSuccess clear Admin")
                            elif cmd == self.name + "resetstaff":
                                if sender in Owner:
                                    Data["user"]["staff"] = {}
                                self.client.sendReplyMessage(msg.id, msg.to, "[ Staff list ]\nSuccess clear Staff")
                            elif self.name + "unban" in cmd:
                                if sender in Owner:
                                    number = cmd.replace(self.name + "unban","")
                                    blacklist = Data["user"]["blacklist"]
                                    member = blacklist[int(number)-1]
                                    try:
                                        del Data["user"]["blacklist"][member]
                                    except Exception as error:
                                        self.client.sendReplyMessage(msg_id, to, str(error))
                            elif cmd == self.name + 'reset' and sender in Owner:
                                try:
                                    settings["addBlacklist"] = False
                                    settings["delBlacklist"] = False
                                    settings["addAdmin"] = False
                                    settings["delAdmin"] = False
                                    settings["addStaff"] = False
                                    settings["delStaff"] = False
                                    self.client.sendReplyMessage(msg.id, msg.to,"Settings Resetted")
                                except Exception as error:
                                    traceback.print_tb(error.__traceback__)
                            elif cmd == self.name + "grouplist":
                                if sender in Owner:
                                    gid = self.client.getGroupIdsJoined()
                                    sd = self.client.getGroups(gid)
                                    ret = "Group List "
                                    no = 0
                                    total = len(gid)
                                    cd = "\nTotal {} Groups ]".format(total)
                                    cd += "\nRemote ]"
                                    cd += "\n{}Ginfo 「Num」".format(str(self.name))
                                    cd += "\n{}Members 「Num」".format(str(self.name))
                                    cd += "\n{}rKick 「Num」 「Nem」".format(str(self.name))
                                    cd += "\n{}Openqr to 「Num」".format(str(self.name))
                                    cd += "\n{}Closeqr to 「Num」".format(str(self.name))
                                    cd += "\n{}Leave 「Num」".format(str(self.name))
                                    cd += "\n{}Invite to 「Num」".format(str(self.name))
                                    cd += "\nNote:"
                                    cd += "\n「Num」= Group"
                                    cd += "\n「Nem」 = Member"
                                    for G in sd:
                                        member = len(G.members)
                                        no += 1
                                        ret += "\n{}. {} | {}".format(no, G.name[0:20], member)
                                    ret += cd
                                    k = len(ret)//10000
                                    for aa in range(k+1):
                                        self.client.sendMessage(to, "{}".format(ret[aa*10000 : (aa+1)*10000]))
                            elif cmd == "!bye" and sender in Owner:
                                if msg.to in Data["protect"]["qr"]: del Data["protect"]["qr"][msg.to]
                                else: pass
                                if msg.to in Data["protect"]["kick"]: del Data["protect"]["kick"][msg.to]
                                else: pass
                                if msg.to in Data["protect"]["invite"]: del Data["protect"]["invite"][msg.to]
                                else: pass
                                if msg.to in Data["protect"]["join"]: del Data["protect"]["join"][msg.to]
                                else: pass
                                if msg.to in Data["protect"]["cancel"]: del Data["protect"]["cancel"][msg.to]
                                else: pass
                                self.client.leaveGroup(msg.to)
                            elif cmd == "rejectall" and sender in Owner:
                                try:
                                    ginvited = self.client.getGroupIdsInvited()
                                    for gid in ginvited:
                                        self.client.rejectGroupInvitation(gid)
                                    self.client.sendReplyMessage(msg.id, to, "Success reject {} Invitation".format(str(len(ginvited))))
                                except Exception as error:
                                    traceback.print_tb(error.__traceback__)
                            elif '/ti/g/' in msg.text.lower():
                                if sender in Owner:
                                    link_re = re.compile('(?:line\:\/|line\.me\/R)\/ti\/g\/([a-zA-Z0-9_-]+)?')
                                    links = link_re.findall(msg.text)
                                    tickets=[]
                                    gids = self.client.getGroupIdsJoined()
                                    for l in links:
                                        if l not in tickets:
                                            tickets.append(l)
                                    for ticket in tickets:
                                        if settings["autoJoinTicket"] == True:
                                            group = self.client.findGroupByTicket(ticket)
                                            if group.id in gids:
                                                self.client.sendReplyMessage(msg.id, to, 'I\'m already in group ' + group.name)
                                                continue
                                            self.client.acceptGroupInvitationByTicket(group.id, ticket)
                                            self.client.sendReplyMessage(msg.id, to,"Success join to %s" % str(group.name))
                            elif self.name + "ginfo" in cmd and sender in Owner:
                                number = removeCmd(self.name + "ginfo",text)
                                groups = self.client.getGroupIdsJoined()
                                ret_ = ""
                                try:
                                    group = groups[int(number)-1]
                                    G = self.client.getGroup(group)
                                    path = "http://dl.profile.line-cdn.net/" + G.pictureStatus
                                    try:
                                        gCreator = G.creator.displayName
                                    except:
                                        gCreator = "Not Found"
                                    if G.invitee is None:
                                        gPending = "0"
                                    else:
                                        gPending = str(len(G.invitee))
                                    if G.preventedJoinByTicket == True:
                                        gQr = "Closed"
                                        gTicket = "Not Found"
                                    else:
                                        gQr = "Opened"
                                        gTicket = "https://line.me/R/ti/g/{}".format(str(self.client.reissueGroupTicket(G.id)))
                                    timeCreated = []
                                    timeCreated.append(time.strftime("%d-%m-%Y [ %H:%M:%S ]", time.localtime(int(G.createdTime) / 1000)))
                                    ret_ += "╔══[ Group Info ]\n"
                                    ret_ += "\n╠ Group Name : {}".format(G.name)
                                    ret_ += "\n╠ Group ID : {}".format(G.id)
                                    ret_ += "\n╠ Creator : {}".format(gCreator)
                                    ret_ += "\n╠ Creat at : {}".format(str(timeCreated))
                                    ret_ += "\n╠ Member : {}".format(str(len(G.members)))
                                    ret_ += "\n╠ Pending : {}".format(gPending)
                                    ret_ += "\n╠ Group Qr : {}".format(gQr)
                                    ret_ += "\n╠ Group Ticket : {}".format(gTicket)
                                    ret_ += "\n╚══[ Finish ]"
                                    self.client.sendImageWithURL(to, path)
                                    self.client.sendMessage(to, str(ret_))
                                    self.client.sendContact(to, G.creator.mid)
                                except Exception as error:
                                    traceback.print_tb(error.__traceback__)
                            elif self.name + "members" in cmd and sender in Owner:
                                try:
                                    number = removeCmd(self.name + "members",text)
                                    groups = self.client.getGroupIdsJoined()
                                    group = groups[int(number)-1]
                                    G = self.client.getGroup(group)
                                    ret_ = "╔══[ Member List ]"
                                    no = 0 + 1
                                    for mem in G.members:
                                        ret_ += "\n╠ {}. {}".format(str(no), str(mem.displayName))
                                        no += 1
                                    ret_ += "\n╚══[ Total {} ]".format(str(len(G.members)))
                                    self.client.sendMessage(to, str(ret_))
                                except Exception as error:
                                    traceback.print_tb(error.__traceback__)
                          
                            elif self.name + "closeqr to" in cmd:
                                if sender in Owner:
                                    number = cmd.replace(self.name + "closeqr to","")
                                    groups = self.client.getGroupIdsJoined()
                                    try:
                                        group = groups[int(number)-1]
                                        G = self.client.getGroup(group)
                                        try:
                                            G.preventedJoinByTicket = True
                                            self.client.updateGroup(G)
                                        except:
                                            G.preventedJoinByTicket = True
                                            self.client.updateGroup(G)
                                        self.client.sendMessage(msg.to, "--==>> CloseQr <<==--\nResult: Success\nGroup: {}".format(G.name))
                                    except Exception as error:
                                        traceback.print_tb(error.__traceback__)
                            elif self.name + "openqr to" in cmd:
                                if sender in Owner:
                                    number = cmd.replace(self.name + "openqr to","")
                                    groups = self.client.getGroupIdsJoined()
                                    try:
                                        group = groups[int(number)-1]
                                        G = self.client.getGroup(group)
                                        try:
                                            G.preventedJoinByTicket = False
                                            self.client.updateGroup(G)
                                            gurl = "line://ti/g/{}".format(str(self.client.reissueGroupTicket(G.id)))
                                            self.client.acceptGroupInvitationByTicket(to,gurl)
                                            self.client.acceptGroupInvitationByTicket(to,gurl)
                                            self.client.acceptGroupInvitationByTicket(to,gurl)
                                        except:
                                            G.preventedJoinByTicket = False
                                            self.client.updateGroup(G)
                                            gurl = "line://ti/g/{}".format(str(self.client.reissueGroupTicket(G.id)))
                                            self.client.acceptGroupInvitationByTicket(to,gurl)
                                            self.client.acceptGroupInvitationByTicket(to,gurl)
                                            self.client.acceptGroupInvitationByTicket(to,gurl)
                                        self.client.sendMessage(msg.to, "--==>> OpenQr <<==--\nResult: Success\nGroup: {}\nTicket : line://ti/g/{}".format(G.name, gurl))
                                    except Exception as error:
                                        traceback.print_tb(error.__traceback__)
                            elif cmd == self.name + "openqr":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    if msg.toType == 2:
                                        group = self.client.getGroup(to)
                                        group.preventedJoinByTicket = False
                                        self.client.updateGroup(group)
                                        groupUrl = self.client.reissueGroupTicket(to)
                                        self.client.sendMessage(msg.to, "--==>> OpenQr <<==--\nResult: Success\nGroup: {}\nTicket : https://line.me/R/ti/g/{}".format(group.name, groupUrl))
                            elif cmd == self.name + "closeqr":
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    if msg.toType == 2:
                                        group = self.client.getGroup(to)
                                        group.preventedJoinByTicket = True
                                        self.client.updateGroup(group)
                                        self.client.sendMessage(msg.to, "--==>> CloseQr <<==--\nResult: Success\nGroup: {}".format(group.name))
                            elif self.name + "leave" in cmd:
                                if sender in Owner:
                                    number = removeCmd(self.name + "leave", text)
                                    groups = self.client.getGroupIdsJoined()
                                    try:
                                        group = groups[int(number)-1]
                                        G = self.client.getGroup(group)
                                        try:
                                            self.client.leaveGroup(G.id)
                                        except:
                                            self.client.leaveGroup(G.id)
                                        self.client.sendMessage(to, "--==>> Remote Leave <<==--\n\nGroup : {}\nSuccess!".format(str(G.name)))
                                    except Exception as error:
                                        traceback.print_tb(error.__traceback__)
                            elif self.name + "invite to" in cmd and sender in Owner:
                                number = removeCmd(self.name + "invite to", text)
                                groups = self.client.getGroupIdsJoined()
                                try:
                                    group = groups[int(number)-1]
                                    G = self.client.getGroup(group)
                                    try:
                                        self.client.inviteIntoGroup(G.id, [sender])
                                    except:
                                        self.client.inviteIntoGroup(G.id, [sender])
                                    self.client.sendMessage(to, "--==>> Remote Invite <<==--\n\nGroup : {}\nSuccess!".format(str(G.name)))
                                except Exception as error:
                                    traceback.print_tb(error.__traceback__)
                            elif self.name + "join to" in cmd and sender in Owner:
                                number = removeCmd(self.name + "invite to", text)
                                groups = self.client.getGroupIdsJoined()
                                try:
                                    group = groups[int(number)-1]
                                    G = self.client.getGroup(group)
                                    contacts = self.client.getContacts(Data["user"]["bots"])
                                    for mi_d in contacts:
                                        self.client.findAndAddContactsByMid(mi_d)
                                        self.client.inviteIntoGroup(G.id, [mi_d])
                                    self.client.sendMessage(msg.to, 'done')
                                except Exception as error:
                                    traceback.print_tb(error.__traceback__)
                            elif "kill" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target in Owner or target in Data["user"]["admin"]:
                                            pass
                                        else:
                                            try:
                                                self.client.kickoutFromGroup(msg.to, [target])
                                                time.sleep(0.1)
                                                Data["user"]["blacklist"][target] = True
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "kick" in cmd:
                                if sender in Owner or sender in Data["user"]["admin"]:
                                    key = eval(msg.contentMetadata["MENTION"])
                                    key["MENTIONEES"][0]["M"]
                                    targets = []
                                    for x in key["MENTIONEES"]:
                                        targets.append(x["M"])
                                    for target in targets:
                                        if target in Owner or target in Data["user"]["admin"]:
                                            pass
                                        else:
                                            try:
                                                self.client.kickoutFromGroup(msg.to, [target])
                                                Data["user"]["blacklist"][target] = True
                                            except Exception as error:
                                                traceback.print_tb(error.__traceback__)
                            elif self.name + "rkick" in cmd:
                                if sender in Owner:
                                    query = removeCmd("rkick", text)
                                    cond = query.split(" ")
                                    num = cond[1]
                                    nem = cond[2]
                                    groups = self.client.getGroupIdsJoined()
                                    try:
                                        group = groups[int(num)-1]
                                        G = self.client.getGroup(group)
                                        midMembers = [contact.mid for contact in G.members]
                                        target = midMembers[int(nem)-1]
                                        name = self.client.getContact(target).displayName
                                        try:
                                            if target in Owner or target in Data["user"]["admin"]:
                                                pass
                                            else:
                                                self.client.kickoutFromGroup(G.id, [target])
                                                self.client.sendMessage(to, "--==>> Remote Kick <<==--\n\nGroup : {}\nVictim: {}\nSuccess!".format(G.name, name))
                                        except Exception as error:
                                            traceback.print_tb(error.__traceback__)
                                    except Exception as error:
                                        traceback.print_tb(error.__traceback__)
                    if msg.contentType == 1:
                        if sender in Owner:
                            if self.mid in settings["changePicture"]:
                                path = self.client.downloadObjectMsg(msg_id)
                                del settings["changePicture"][self.mid]
                                self.client.updateProfilePicture(path)
                                self.client.sendMessage(to,"Success change picture profile")
                            if settings["changeCover"] == True:
                                path = self.client.downloadObjectMsg(msg_id, saveAs="cover.bin")
                                self.client.updateProfileCover(path)
                                self.client.sendMessage(to, "Success change cover picture")
                                settings["changeCover"] = False
                    if msg.contentType == 13:
                        if sender in Owner or sender in Data["user"]["admin"]:
                            if settings["addBlacklist"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["blacklist"]:
                                    self.client.sendMessage(to, "Already in Blacklist")
                                else:
                                    Data["user"]["blacklist"][msg.contentMetadata["mid"]] = True
                                    self.client.sendMessage(to, "Added to Blacklist")
                            if settings["delBlacklist"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["blacklist"]:
                                    del Data["user"]["blacklist"][msg.contentMetadata["mid"]]
                                    self.client.sendMessage(to,"Remove from Blacklist")
                                else:
                                    self.client.sendMessage(to,"Not found!")
                    if msg.contentType == 13:
                        if sender in Creator:
                            if settings["addwordbl"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["wordbl"]:
                                    self.client.sendMessage(to, "Already in WordBlacklist")
                                else:
                                    Data["user"]["wordbl"][msg.contentMetadata["mid"]] = True
                                    self.client.sendMessage(to, "Added to WordBlacklist")
                            if settings["delwordbl"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["wordbl"]:
                                    del Data["user"]["wordbl"][msg.contentMetadata["mid"]]
                                    self.client.sendMessage(to,"Remove from WordBlacklist")
                                else:
                                    self.client.sendMessage(to,"Not found!")
                                    
                    if msg.contentType == 13:
                        if sender in Owner:
                            if settings["addAdmin"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["admin"]:
                                    self.client.sendMessage(to, "Already in Admin")
                                else:
                                    Data["user"]["admin"][msg.contentMetadata["mid"]] = True
                                    self.client.sendMessage(to, "Added to Admin")
                            if settings["delAdmin"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["admin"]:
                                    del Data["user"]["admin"][msg.contentMetadata["mid"]]
                                    self.client.sendMessage(to,"Remove from Admin")
                                else:
                                    self.client.sendMessage(to,"Not found!")
                    if msg.contentType == 13:
                        if sender in Owner or sender in Data["user"]["admin"]:
                            if settings["addStaff"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["staff"]:
                                    self.client.sendMessage(to, "Already in Staff")
                                else:
                                    Data["user"]["staff"][msg.contentMetadata["mid"]] = True
                                    self.client.sendMessage(to, "Added to Staff")
                            if settings["delStaff"] == True:
                                if msg.contentMetadata["mid"] in Data["user"]["staff"]:
                                    del Data["user"]["staff"][msg.contentMetadata["mid"]]
                                    self.client.sendMessage(to,"Remove from Staff")
                                else:
                                    self.client.sendMessage(to,"Not found!")
        except Exception as error:
            traceback.print_tb(error.__traceback__)
