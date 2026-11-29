# North of Loring: B-52G 1969 lead, F-106A 1966 first look

Started 2026-11-25. Desk work only. **Nothing here has been visited.** Labels as in `00_candidates.md`.

## Update, 25 Nov evening: the patch is probably the 1965 KC-135A, not the B-52

- **1952 full-resolution frame (`AR1UL0000010171`, 0.6 m/pixel, north-up):** no patch. The spot is forest crossed by a 1952 logging road with strip-cut skid trails. The winding trail on the 1975 photo is that logging road. **Solid**: the patch is new after May 1952.
- **Noddin's KC-135A page** (https://www.mewreckchasers.com/KC13565.html): #3 engine drag brace failed, engines 3 and 4 separated, the aircraft "entered 90 degree right bank and crashed into the woods 12,650 feet north of the runway". He found it in October 2009: wreckage in a swamp, wing skin, landing gear, and the right-wing impact still visible in the tree line.
- **Distance match:** 12,650 ft = 3.86 km; the patch is 3.83 km past the north end of the runway, on the right of the centreline. **Probable**: the patch is the KC-135A crash site (already known to Noddin), not the B-52.
- **B-52G:** Press Herald (Joseph Owen, 4 Sep 2020): "crashes into a bog about 3 miles north of the base"; rescuers took three hours to "bulldoze a path and wade waist-deep through a swamp", "guided by the glow of the burning wreckage". So the B-52 should be farther out than the KC-135A, about 4.5–5 km past the runway end, probably also on the right.
- **The decisive image:** the KH-7 frames of 29 April 1965 (`DZB00401700014H001001/H002001`) were taken 4 months after the KC-135A crash and 4 years before the B-52. If the patch is there, it is the KC-135A. They are order-only (scan on request); the free previews are about 59 m/pixel, too coarse.
- **2017 canopy heights** (point-cloud tile `19TEN583205`, `scripts\04_chm.py`, `out\lidar\patch_chm*`): the patch is now about 12 m forest; the area has been logged and thinned repeatedly. No outline survives that separates it.
- **1972 frames (1:130,000):** downloaded; the patch sits at the very edge of both; not used.

**Next:** treat the patch as the calibration target. Compare 1952 and 1975 over the zone 4–5.5 km past the runway end, right of the centreline (around and beyond Little Black Brook Lake), for a second new scar.

## Short version (first pass, before the update above)

1. **Bare patch in the bog, 1975.** The 25 May 1975 USGS orthophoto (Van Buren SW 1:24,000) shows a sharp, very bright, irregular patch in the forested bog north of Loring, about **100 m wide and 250 m long, long axis roughly N–S**. Centre about **47.0036 N, 67.8857 W** (NAD83; good to about ±30 m). A thin winding trail runs to it from the north-west and on south. **Solid** for the patch; what it is: **Lead**.
2. **It fits the B-52G 58-0215 crash (4 Sep 1969) on distance and side.** It lies 3.8 km (2.4 mi) beyond the north end of the runway ("3 mi N of AFB" in Noddin's list; "2 miles north" in ASN), and about 1.3 km right (east) of the extended centreline. The B-52 lost all four right engines on takeoff; thrust from the left engines alone would pull it right. The patch's long axis is close to the runway heading (346° true).
3. **A straight raised causeway was built through the patch later.** Lidar (2017) shows a graded causeway with two pull-outs running 1.3 km NW–SE from the esker by Little Black Brook Lake and dead-ending in the bog at 47.0011 N, 67.8832 W. It passes straight through the 1975 patch. It is not on the 1975 photo, so it is post-1975. Purpose unknown.
4. **Not yet ruled out: the KC-135A 61-0265 crash (4 Jan 1965), "N of Butterfield Lk."** Butterfield Lake (about 46.995 N, 67.9025 W, read off the 1953 map) sits almost on the extended centreline about 3 km out, and the patch is about 1.3 km ENE of it. Noddin has documented the KC-135A site, so his location for it would settle which crash this is. If the patch is just N of the lake on the centreline, it is the KC-135A; this one is off to the right.
5. **Not yet ruled out: natural open bog.** The 1975 photo has other pale patches nearby (about 400 m west and 250 m east). The 1952 preview image (8 m/pixel, heavily compressed) shows trails at the spot but no obvious matching patch. **The full-resolution 1952 frame (`AR1UL0000010171`, 1:23,600) is the test**: if the patch is already there in 1952, it is natural.

## Evidence

| Source | What it shows |
|---|---|
| USGS Van Buren 1:62,500, 1951 | Little Black Brook Lake (803 ft), open swamp south of it, dashed trail, spot height 781 near the patch. No causeway. |
| USGS Fort Fairfield NW 1:24,000, 1953 | Butterfield Lake at the top edge, NW of the runway's north end. |
| USGS aerial 19 May 1952, frame 1-171 (`AR1UL0000010171`), preview only | Printed south-up. Little Black Brook Lake with pale fringe, Big Black Brook Lake, Deer Lake. Winding trails across the bog. No clear patch at the spot (preview too coarse to be sure). |
| USGS Van Buren SW orthophotoquad, photo 25 May 1975 | The bright patch; winding trail to it; no causeway. Georeferenced from the printed 1,000 m UTM grid (NAD27), converted to NAD83. Check: the east shore of Little Black Brook Lake lands within about 1 m of the lidar shore. |
| USGS 1 m lidar, ME Eastern B1 2017 | The causeway, two pull-outs, a thin trail branching SE, natural ring-shaped peat mounds across the bog. No crater or debris relief at the patch. |

Runway (from lidar): north end about 584306 E, 5202357 N (UTM 19N NAD83), heading about 346° true (magnetic 01/19).

## The three takeoff crashes north of the runway (Noddin, list-9.doc)

- 9 May 1962 (list date 5/9/1962), Limestone, KC-135A 56-3618, 42 ARS: water-injection problem on takeoff, "crashed and burned by Willard Rd."
- 4 Jan 1965, Caswell, "N of Butterfield Lk.", KC-135A 61-0265, 42 ARS (list: "42 FRS"): engine mount failed on takeoff, rolled over, crashed and burned. 4 killed. Documented by Noddin.
- 4 Sep 1969, Caswell, "3 mi N of AFB", B-52G 58-0215, 42 BW: water-injection problem, all 4 right engines flamed out. 7 killed. Unfound as of his 2012 list.

## F-106A 58-0789 (17 Mar 1966, near Gerard Pond)

Lidar over Gerard Pond and the bog to its west (`out\lidar\f106_*`, depression list `f106_depressions.csv`): nothing yet stands out from the natural ring mounds. Not examined closely. Needs the 1972 frames (queued) and ideally the 1965 KH-7 and 1978 KH-9 frames, which have to be scanned on request.

## Next

1. Full-resolution 1952 frame `AR1UL0000010171` (requested 25 Nov) and the 1972 frames `AR5720006894146/47` (requested 25 Nov): is the patch absent in 1952 and fresh in 1972?
2. Noddin's location for the 1965 KC-135A site, to keep the two crashes apart.
3. 1969 newspaper accounts (Bangor Daily News, Aroostook Republican) for where rescuers bulldozed in from.

## Files

- `scripts\03_lidar.py`: hillshade, local relief and closed-depression list from 1 m lidar for any box (finds the tiles itself).
- `out\lidar\b52_*`, `runway_*`, `f106_*`; `data\topo\vbsw75_causeway*.png` (1975 photo crops); `data\browse\` (USGS preview images).
