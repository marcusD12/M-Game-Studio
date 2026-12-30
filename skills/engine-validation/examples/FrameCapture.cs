using UnityEngine;
using System.IO;
using System.Collections.Generic;

public sealed class FrameCapture : MonoBehaviour {
    public int targetFps = 60, samples = 600, warmup = 30;
    [System.Serializable] class Trace {
        public int target_fps;
        public List<float> frame_ms = new List<float>();
    }
    readonly Trace trace = new Trace();
    void Update() {
        if (warmup-- > 0) return;
        float ms = Time.unscaledDeltaTime * 1000f;
        if (ms > 0) trace.frame_ms.Add(ms);
        if (trace.frame_ms.Count < samples) return;
        enabled = false;
        trace.target_fps = targetFps;
        string path = Path.Combine(Application.persistentDataPath, "frames_" + System.Guid.NewGuid() + ".json");
        File.WriteAllText(path, JsonUtility.ToJson(trace));
        Debug.Log(path);
    }
}
