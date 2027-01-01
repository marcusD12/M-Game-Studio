extends SceneTree
var peer=ENetMultiplayerPeer.new()
var args=OS.get_cmdline_user_args()
var role=args[0]
var port=int(args[1])
var mode=args[2]
var sent=false
var requests={}
var acknowledgements={}
var count=0
func _initialize():
    var err
    if role=="host":
        peer.set_bind_ip("127.0.0.1")
        err=peer.create_server(port, 3)
    else:
        err=peer.create_client("127.0.0.1",port)
    if err!=OK:
        quit(2)
func sendmsg(id,msg):
    peer.set_target_peer(id)
    peer.put_packet(JSON.stringify(msg).to_utf8_buffer())
func _process(_dt):
    count+=1
    if count>1200:
        quit(2)
        return false
    peer.poll()
    if peer.get_connection_status()!=MultiplayerPeer.CONNECTION_CONNECTED:
        return false
    if role!="host" and not sent:
        sendmsg(1,{"request":"finish","player":role})
        if mode=="retry":
            sendmsg(1,{"request":"finish","player":role})
        sent=true
    while peer.get_available_packet_count()>0:
        var sender=peer.get_packet_peer()
        var data=JSON.parse_string(peer.get_packet().get_string_from_utf8())
        if role=="host":
            if data.has("request"):
                if requests.has(sender):
                    print("RETRY ", sender)
                    continue
                requests[sender]=true
                if requests.size()==3:
                    var score=0
                    for i in range(2 if mode=="duplicate" else 1):
                        score+=1
                        print("EVENT ", JSON.stringify({"tick":10,"event":"score","round":"r1","award":"finish"}))
                    var state={"points":score,"round":"r1"}
                    print("STATE ",JSON.stringify(state))
                    sendmsg(0,state)
            elif data.has("ack") and requests.has(sender):
                acknowledgements[sender]=true
                if acknowledgements.size()==3:quit()
        else:
            if mode=="diverge" and role=="c3": data.points+=1
            if args[3]=="normalized":data.points=int(data.points)
            print("STATE ",JSON.stringify(data))
            sendmsg(1,{"ack":role})
            create_timer(0.1).timeout.connect(quit)
    return false
