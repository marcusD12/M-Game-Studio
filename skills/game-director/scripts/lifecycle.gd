extends SceneTree
# Disposable headless node lifecycle test. No project assets or saves.
var orphan_start: int
var count_start: int
var batch: Node
var frames := 0
var samples := []
func baseline():
    orphan_start = int(Performance.get_monitor(Performance.OBJECT_ORPHAN_NODE_COUNT))
    count_start = int(Performance.get_monitor(Performance.OBJECT_NODE_COUNT))
func _process(_dt):
    if frames == 0: baseline()
    if frames > 0 and is_instance_valid(batch):
        printerr("Round root survived queue_free")
        quit(1)
        return false
    if frames % 100 == 0:
        var orphan_delta = int(Performance.get_monitor(Performance.OBJECT_ORPHAN_NODE_COUNT)) - orphan_start
        var nodes = int(Performance.get_monitor(Performance.OBJECT_NODE_COUNT)) - count_start
        samples.append(Performance.get_monitor(Performance.MEMORY_STATIC))
        if orphan_delta != 0 or nodes != 0:
            printerr("Unexpected node delta ", nodes, " orphans ", orphan_delta)
            quit(1)
            return false
    if frames == 2000:
        print(JSON.stringify({"cycles":frames,"static_bytes":samples,"scope":"headless synthetic node churn"}))
        quit()
        return false
    batch = Node3D.new()
    root.add_child(batch)
    for i in range(32):
        var n = Node3D.new()
        batch.add_child(n)
        n.position = Vector3(i, frames % 100, i % 4)
    batch.queue_free()
    frames += 1
    return false
