extends Node
# Add to a running scene. Use a fresh user:// path per session.
@export var target_fps := 60
@export var samples := 600
@export var warmup := 30
var last := -1
var frames := []
var output := ""
func _ready():
    process_mode = Node.PROCESS_MODE_ALWAYS
    output = "user://frames_%d_%d.json" % [int(Time.get_unix_time_from_system()), Time.get_ticks_usec()]
func _process(_delta):
    var now := Time.get_ticks_usec()
    if warmup > 0:
        warmup -= 1
    elif last >= 0 and now > last:
        frames.append((now-last)/1000.0)
    last = now
    if frames.size() >= samples:
        set_process(false)
        var file := FileAccess.open(output, FileAccess.WRITE)
        if file == null:
            push_error("Could not open " + output)
            return
        file.store_string(JSON.stringify({"target_fps":target_fps,"frame_ms":frames}))
        file.close()
        print(ProjectSettings.globalize_path(output))
