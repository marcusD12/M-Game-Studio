# Environmental life • 8.0

Pick an original location. Choose two or three visible consequences of a single event and keep quieter regions. Match the user's aesthetic. Compare dry, onset, peak, release and recovery from one camera, then inspect a moving pass. Separate test signals from engine footage.

## Run locally from game-director

Python 3.10+. Run python scripts/life_test.py for regression checks. Run python scripts/life.py for 360 JSON states or pass a file containing an array of control dictionaries, one per tick at 30 Hz. Unspecified controls revert to defaults each tick. Drive real 3D lights, materials, cloth and particles with the signals. Use the scene-realism 3D review before exporting. For the dashboard use python scripts/director.py suite input.json --out NEW with this small example

```json
{"schema":1,"build":"weather","scenario":"exit water","checks":[{"tool":"environment","data":{"frames":[{"immersion":1},{"immersion":1},{"immersion":1},{}]}}]}
```

This reports final state and peak magnitudes. Measurements use artistic normalized controls, not physical predictions. Use an accumulator for fixed 1/30 second ticks and interpolate for display. Call advance(previous, controls, 1/30) on trusted states, starting from {}. Retain the returned dictionary for the next update. Save per stable object ID, persist across unloads, restore before first draw and explicitly reset on a new game. Apply rain, sun and wind consistently in a cell. Override local shelter, contact and material properties per object. Inputs are 0–1 except signed wind and Celsius temperatures. Use binary immersion. Bind to engine materials, particles or bones separately.

## Signals and shot checks

- opening times wind drives signed curtain sway. Pin the top, increase bend toward the hem and limit wall penetration. Close the window while wind persists.
- sun and dust drive motes. Use a light volume, occlusion and low contrast. Keep actual dirt independent of whether the beam is visible.
- immersion and exposed rain drive wet cloth. Feed wet to roughness and darkening, drip to hem emitters. Stop dripping as cloth dries. Avoid identical treatment of waterproof shells and cotton.
- exhale and air_c drive breath. Spawn at the mouth, detach into wind, fade without obscuring eyes. The threshold is an art control.
- grass_contact drives flatten. Stamp footprints in world space with direction and let older cells recover. Test overlapping paths.
- lamp drives insects. Use irregular loops, intermittent stalls and exits around an offset light. Reduce activity in wind and rain. Avoid straight-line homing.
- Compare glass_c to local dew_c to drive fog. Use near-edge masks, wipe trails and gradual evaporation. Compute dew point externally for the relevant side of the glass.
- disturb and normalized slope drive stone_speed and bounded stone_distance. Move along the downhill tangent, stop against obstacles and hand off to rigid bodies near camera.
- rub accumulates wear. Mask chair edges, drawer pulls and frequently contacted surfaces. Persistent wear survives rain.
- rain times exposure feeds pool. Split roofs into catchments, tune drain and route overflow to a lower edge emitter. Verify a covered control remains dry.
- dust and wetness influence dirt. Apply to trouser cuffs, hems and elbows, washing loose dirt before permanent wear.
- For far details preserve state at reduced update cost. Batch contact events, cap particles and avoid duplicating authoritative gameplay logic. Use Unreal Niagara data channels for shared events where available, Unity material property blocks or Godot instance shader uniforms where appropriate. Profile the target hardware.

## Public evidence and original exercises

Rockstar's public gallery groups locations such as Vice City, Leonida Keys and Grassrivers. Compare material histories across an original city awning, salt-exposed dock and marsh shelter. Use matching weather controls with different exposure. Official footage and publisher announcements establish visual references. Digital Foundry is independent commentary. Neither confirms the internal simulation used. No proprietary files or game assets are packaged.

Take-Two navigation patent US11071916B2 describes coarse and finer navigation graphs. The locomotion patent US11620781B1 discusses attributed movement blocks. Treat these as background. Neither establishes GTA VI implementation. In original projects, check that distant world state remains consistent when approached and that contact effects follow actual foot plants. Rockstar's SIGGRAPH sky work concerns Red Dead Redemption 2. Use sky lighting consistency as a design exercise only.

The insect study supports circuitous flight near artificial lights. NOAA explains dew formation on cooled surfaces. Use a lit 3D pane with spatial condensation and verify parallax through glass.

- Grand Theft Auto VI - Rockstar Games https://www.rockstargames.com/VI/media/screenshots
- Rockstar Games Releases Trailer 2 for Grand Theft Auto VI https://www.take2games.com/ir/news/adding-multimedia-rockstar-games-releases-trailer-2-grand-theft
- Grand Theft Auto 6 Trailer 2 Tech Breakdown - Incredible Realism, Impressive RT, Astonishing Detail - YouTube https://www.youtube.com/watch?v=9zVIy_La7nk
- System and method for virtual navigation in a gaming environment https://patents.google.com/patent/US11071916B2/en
- System and method for virtual character locomotion https://patents.google.com/patent/US11620781B1/en
- SIGGRAPH 2019 Advances in Real-Time Rendering course https://advances.realtimerendering.com/s2019/
- Niagara Data Channels Overview https://dev.epicgames.com/documentation/unreal-engine/niagara-data-channels-overview?lang=en-US
- NOAA's National Weather Service - Glossary https://forecast.weather.gov/glossary.php?word=DEW
- Why flying insects gather at artificial light https://www.nature.com/articles/s41467-024-44785-3
- Rockstar trailer index https://www.rockstargames.com/VI/launch-trailer
