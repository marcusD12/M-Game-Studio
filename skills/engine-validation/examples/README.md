# Frame interval adapters
Copy one adapter into a disposable scene. Add the Godot 4 script to a Node or the Unity C# file to a GameObject. Set positive samples and target FPS, then play the chosen route. The output path appears in the log after capture. Use the resulting JSON as the input to the hardware-profiles performance analyzer. Remove the component after recording. Record hardware, build and route separately. Measure a standalone run before drawing performance conclusions. These measure update intervals including stalls and pauses, not GPU work or display latency.

https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html
https://docs.unity3d.com/ja/6000.0/ScriptReference/Time-unscaledDeltaTime.html
