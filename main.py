from class404 import LineBot
import threading

__name__ = 'Ajay'
__version__ = 'ajayCl'


def login(name, authToken):
    bot = LineBot(name, authToken)

node = "ubb5b4ba9ce1b5e090e8c33f1119d71ac:aWF0OiAxNjEzMTE2MTk5ODU0Cg==..zypRW/OBIEaJhsxueydxfm0yWdQ="

node1 = "ubc0c4d3bfde7a37626d62b669124a937:aWF0OiAxNjEzMTQ1MzI0MzE1Cg==..vzz5CF/S+ByYl4Ok3mHhqeVCw2I="

#node2 = "u6eb2d931aae41ba3c22db835781470a2:aWF0OiAxNTgyMjc4MTM5NDQ0Cg==..PMgf6Ij45StXzXNEbL8K5+YO3JM="

node2 = "ua271332f67f10f0491687aadc1657151:aWF0OiAxNjEzMTQ2NzQwMDAxCg==..O1PGtgDRjwaAGBsbnxY1yow9A1M="

#node4 = "ub29eb800db24f4fb71116369cd760853:aWF0OiAxNTgyMjc4MjgwNjUzCg==..ZTPiamtE1mX9Q5vDRsan/P9PKUg="

#node5 = "ucd1a20b553336c26b78059a27c37d510:aWF0OiAxNTgyMjc4MjgwNjA2Cg==..E3pmXi6xf5OHIzwA37jQ0MehnUY="

#node6 = "ue83ca6eb516b86ccf378eefc9c983ea4:aWF0OiAxNTgyMjc4MTM5MzAzCg==..pkZEkYysDz80MSLpsPpnskGf+oQ="

#node7 = "uf460f4ad5f4c45cf2fe8fd7dddbe1b82:aWF0OiAxNTgyMjc4MTYyNzUyCg==..zm1AqsvLIHclcy4nweBquDYimoA="

#node8 = "u9c9fc5020a9473d20eff6348b110f0fd:aWF0OiAxNTgyMjc4MTM5NDEyCg==..k2vBbgRbFFZFeHdN1JAvHgPK0jI="

#node9 = "u50dd5847bb12d282aecd12be3f85180c:aWF0OiAxNTgyMjc4MTM5MzY2Cg==..KvmLm5x90WCTUQc5v5VAnG9Lml8="


n = threading.Thread(target=login, args=('gat', node)).start()

n = threading.Thread(target=login, args=('got', node1)).start()

n = threading.Thread(target=login, args=('get', node2)).start()

#n = threading.Thread(target=login, args=('beb4', node3)).start()

#n = threading.Thread(target=login, args=('beb5', node4)).start()

#n = threading.Thread(target=login, args=('beb6', node6)).start()

#n = threading.Thread(target=login, args=('beb7', node7)).start()

#n = threading.Thread(target=login, args=('beb8', node8)).start()

#n = threading.Thread(target=login, args=('beb9', node9)).start()
