extends SceneTree
class Probe:
    extends Node
    var events=[]
    func _input(e):
        if e.is_action_pressed("rg_join"):events.append(e.device)
var probe=Probe.new()
func _initialize():
    InputMap.add_action("rg_join")
    var binding=InputEventJoypadButton.new()
    binding.device=-1
    binding.button_index=JOY_BUTTON_A
    InputMap.action_add_event("rg_join",binding)
    root.add_child(probe)
    run.call_deferred()
func run():
    Input.action_press("rg_join")
    await process_frame
    var result={"polled":Input.is_action_pressed("rg_join"),"before":probe.events.duplicate()}
    Input.action_release("rg_join")
    await process_frame
    for i in [0,1,2,3]:
        var e=InputEventJoypadButton.new()
        e.device=i
        e.button_index=JOY_BUTTON_A
        e.pressed=true
        Input.parse_input_event(e)
    await process_frame
    await process_frame
    result["devices"]=probe.events
    print("PROBE ",JSON.stringify(result))
    quit()
