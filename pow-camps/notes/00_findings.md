# WWII German POW woods camps: Spencer Lake (Hobbstown) and Seboomook

Started 2026-11-25. Desk work only. **Nothing here has been visited.**

Labels: **Solid** = printed in a source or plain on a map, photo or lidar. **Probable** = fits, one link unproven. **Lead** = worth a look, not established.

## Short version

1. **Spencer Lake camp: best candidate is "Hobbstown Depot Camp" at the head of Fish Pond**, about 45.463 N, 70.296 W. Fish Pond is the next pond north of Spencer Lake, joined to it at the narrows. The name and its buildings are on the 1958 USGS sheet and are **not** on the 1932 sheet, so the depot was built between those dates. That window takes in 1944. **Lead**: nothing yet ties the depot to the prisoners.
2. **Lidar shows two gravel pits on the road where the 1958 map draws the depot** (pit centres about 45.4642 N, 70.2958 W and 45.4613 N, 70.2962 W). If the camp was here, much of it may have been dug away. **Solid** for the pits; the overlap rests on reading positions off a 1:62,500 map (good to roughly 100–150 m).
3. **Seboomook** was already worked through in `../private-project\notes\24_seboomook.md` (1923 company plan put on the ground, candidate barracks bench, guard-tower reading of the wartime photo). The 1954 USGS frame `AR1VCV000010027` adds a view of the farm eight years after closure: the straight farm road, field drains, a dark-roofed building north of the road, a row of pale rectangles south of the road near the store, and a long rectangular outline beside the road at the west end. Not yet georeferenced against the lidar.

## Sources and what they say

- **Down East**, Ron Joseph, "The German POWs Who Tried to Flee Maine for Argentina", Dec 2014: https://downeast.com/escape-spencer-lake/
  - "the Hobbstown prisoner of war camp on Spencer Lake's north end, a mile from the Yeatons' camp". The Yeatons ran a logging camp "on the edge of" Spencer Lake.
  - Built by Hollingsworth & Whitney; "22-building" facility; "barbed wire and guard towers"; built for 250, 310 men at the peak (March 1945). Prisoners came by train to Bingham on 10 July 1944, then a 50-mile truck ride. Operated "until April 1946".
  - Three prisoners escaped on 7 March 1945 from an ice-cutting job and were caught near West Forks on 12 March.
  - A hermit, Bill Hall, lived from 1932 in a cabin "halfway between the logging camp and the POW compound".
- Other articles (Sun Journal, Maine Encyclopedia, Maine Atlas, Maine History journal) refused automated fetches. A search summary says one article calls "a Dutch oven" all that remains, and that sources disagree on whether there is a marker. **Lead**, unread.

## Maps

| Sheet | What it shows at the north end of Spencer Lake |
|---|---|
| USGS Spencer 1:62,500, 1932 (`ME_Spencer_807682_1932`) | "Spencer Lake Camps, Gerard P.O." at the narrows (about 14 building symbols). Trail up the east side of Fish Pond. **No building at the head of Fish Pond.** |
| USGS Spencer Lake 1:62,500, 1958 (`ME_Spencer Lake_460901_1958`) | "Spencer Lake Camps" at the narrows as before. **"Hobbstown Depot Camp"**: three building symbols and two cleared patches on the road at the head of Fish Pond, east of Chub Pond's outlet. Roads now reach it from north and south. |
| USGS Spencer Lake 1:24,000 orthophotoquad, 1977 | Photo base; too coarse at screen size to read. Not examined closely. |

Crops: `data\topo\s32_fishpond.png`, `data\topo\s58_fishpond.png` (git-ignored; rebuild from the PDFs in `data\topo\`).

**Reading.** "North end of Spencer Lake" fits either place loosely. The narrows was an old sporting camp with a post office; a new 22-building compound built in 1944 by a paper company is more likely to be the company depot that first appears on the 1958 map. "A mile from the Yeatons' camp" cannot be tested until the Yeaton camp is placed.

## Lidar (USGS 1 m, Western Mountains 2024)

- `out\lidar\depot_core_hs.png`: the depot area. A north–south road with two gravel pits on its east side, a flat strip at the north pit's north end, and the Chub Pond outlet brook to the south-west. No building platforms stand out yet.
- `out\lidar\sn_narrows_hs.png`: the narrows and Spencer Lake Camps. Not yet read closely.

## Air photos (USGS EarthExplorer, via M2M)

The earliest frames over the north end are from **8 Sept 1951** (1:67,680), five years after the camp closed. Then 1958 (1:55,000) and **9 May 1959 (1:31,000)**, the sharpest. No wartime frame exists in the catalogue. Full list: `out\frames_spencer_north.csv`.

Requested: `ARA000730020022` (1951) and `AR1VTP000010029` (1959), high and medium resolution. **As of 25 Nov 2026 16:00 both are still "Staging" at USGS** (as is every request made that day, including the Arnold and crash-scar ones; the Moosehead requests of 22 Nov completed). The requests stay on the account under the labels `powcamps` and `powcamps_med`; `scripts\04_retrieve.py` saves them when they come through.

Lidar at the narrows (`out\lidar\sn_narrows_hs.png`) shows nothing rectangular. A camp taken down in 1946 is more likely to show on the air photos than in the ground surface.

## Open

- Read the 1951 and 1959 frames: look for a cleared compound, building rows, and a fenced rectangle at the depot and at the narrows.
- Place the Yeaton logging camp.
- Georeference the 1954 Seboomook frame against the lidar to test the barracks bench (private-project notes/24, N1–N2).
- The unread articles; the UMaine POW collection (digitalcommons.library.umaine.edu/pow); camp inspection reports in National Archives RG 389.

## Land and law

Not checked. Most of Hobbstown is commercial timberland. No digging or collecting anywhere (see `shortlist.md`, "The law, in one place").

## Files

- `scripts\01_search.py` (catalogue search), `02_lidar.py` (lidar hillshade and relief), `03_download.py` (request frames), `04_retrieve.py` (poll the queue). M2M client: `..\arnold-1775\scripts\m2m.py`; credentials only from the environment.
