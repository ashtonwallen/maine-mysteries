# Arnold 1775: historical air and satellite photos from USGS EarthExplorer

Desk research, 25 Nov 2026, using the USGS EROS Machine-to-Machine (M2M) service on the user's account. Nothing here has been checked on the ground.

## Short version
- **No pre-flood air photo of the drowned Dead River valley is in EarthExplorer.** The 1940-42 flights stop at the Carry Ponds. The last 1942 frame ends about 100 m east of the portage 4 gap. The earliest frames over Bog Brook and Flagstaff are from 13 Oct 1951, a year after Long Falls Dam closed.
- **The early reservoir frames show the lake already full.** I georeferenced the 13 Oct 1951 and 14 May 1956 frames against the lidar. Both put W1, the Bog Brook mouth and the "one mile up" camp under open water, with shorelines close to today's full pool. So these photos do not show the drowned bog or channel.
- **Declassified satellite photos (CORONA 1965/1969, KH-7 1964, KH-9 1971-83) cover the whole route but need a scan order.** The free, already-scanned ones are low-resolution cartographic frames, which are useless at this scale. I placed no orders.
- **The Kennebec section has the oldest cover:** 1940 (Aug and Oct) from Augusta to Norridgewock and up the river, and 1942 for the upper Kennebec and the Carry Ponds.
- **Canada (Height of Land to Lac Mégantic):** only the 1958 USAF flight and later US flights reach over the border. No pre-1958 frames.

## How
- `scripts/m2m.py`: client. It calls `login-token` with the ERS username and an application token from the environment (`USGS_USER`, `USGS_TOKEN`, user scope). The API key goes in the `X-Auth-Token` header. The password `login` endpoint was retired on 26 Feb 2025 (USGS "M2M Application Token Documentation"). The account's permissions are `user`, `download` and `order`.
- `scripts/11_eros_inventory.py`: runs `dataset-search` over six corridor boxes, then `scene-search` (full metadata) on every air-photo, declassified or ortho dataset that turned up. All calls are sequential. Raw JSON is in `data/eros/` (git-ignored).
- `scripts/12_eros_summary.py`: writes `out/eros/flights.csv` (one row per dataset, flight and date) and `out/eros/points.csv` (every frame whose footprint contains each route point).
- `scripts/13_eros_download.py`: `download-options`, `download-request`, `download-retrieve`, one file at a time, into `data/eros/frames/` (git-ignored).

Corridor boxes (W, S, E, N):
| Box | Stretch | Bounds |
|---|---|---|
| kennebec_lower | Fort Western (Augusta) to Norridgewock | -69.90, 44.29, -69.68, 44.78 |
| kennebec_upper | Norridgewock to the Carrying Place | -70.00, 44.70, -69.78, 45.16 |
| carry_ponds | Great Carrying Place | -70.21, 45.14, -69.92, 45.20 |
| dead_river_flagstaff | Dead River under Flagstaff Lake | -70.48, 45.12, -70.15, 45.30 |
| north_branch_chain | North Branch and Chain of Ponds | -70.75, 45.18, -70.40, 45.42 |
| height_of_land_megantic | Height of Land to Lac Mégantic | -71.00, 45.34, -70.68, 45.62 |

## Coverage by dataset
In total 7,451 frames across 15 datasets. "Download" means the scan can be fetched now. "Scan order" means USGS must scan the film first.

| Dataset | What it is | Years on the route | Scale / resolution | Access |
|---|---|---|---|---|
| `aerial_combin` (Aerial Photo Single Frames) | USGS, USAF and other agency film | Kennebec 1940, 1942, 1953, 1956, 1960 onward. Carry Ponds 1942, 1951, 1956, 1958, 1960. Dead River 1951, 1956, 1958, 1959, 1960, 1977. North Branch 1951 onward. Height of Land 1958 onward | 1:24,000 to 1:131,000 | Download (high and medium resolution scans) |
| `nhap` (NHAP) | National High Altitude Photography | 1985-86 | 1:80,000 B&W | Download |
| `napp` (NAPP) | National Aerial Photography Program | 1991-99 | 1:40,000 | Download |
| `doq_qq` | Digital orthophoto quarter-quads | 1991-99 | 1 m | Download |
| `high_res_ortho` | Orthoimagery | 2003-13 | 0.075-1 m | Download |
| `corona2` (Declass 1) | CORONA KH-4/4A/4B and cartographic | 1962-65, 1969 | KH-4 stereo ~2-8 m; cartographic ~140 m | High-resolution frames: scan order. Cartographic: download |
| `declassii` (Declass 2) | KH-7 Gambit | one frame, 24 Sep 1964, over Eustis to Chain of Ponds | 2-4 ft | Scan order |
| `declassiii` (Declass 3) | KH-9 Hexagon mapping camera | 1971, 1976, 1978, 1979, 1983 | 2-4 ft (stated) | Scan order (one 1971 frame downloadable) |

Earliest flights per stretch (aerial_combin):
| Stretch | Flight dates (catalogue) | Scale | Example frames |
|---|---|---|---|
| Augusta to Norridgewock | 22 Aug 1940, 11 Oct 1940 (project M0000); 17 Sep 1942 (AF000) | 1:44,000, 1:43,100 | AR1M00000070077, AR1AF0000040002 |
| Upper Kennebec, Carrying Place east end | 11 Oct 1940; 17 and 26 Sep 1942; 4 Oct 1942 | 1:44,000, 1:43,100 | AR1AF0000040173 |
| Carry Ponds (portages 1-3) | 4 Oct 1942 (AF000, frames 050094-099 and 050120-124) | 1:43,100 | AR1AF0000050124 reaches -70.141, just short of the gap |
| Bog Brook, drowned Dead River, Flagstaff | 13 Oct 1951 (project 00073, frames 070293-296); 14 May 1956 (VLV00); 1958 (55AM49); 9 May 1959 (VTP00); 1960 (59330) | 1:67,680; 1:33,000; 1:55,000; 1:31,000; 1:60,000 | ARA000730070294, AR1VLV000020059 |
| North Branch, Chain of Ponds | 8 Sep 1951 (00073, edge only); 1958 (55AM49); 1959 (VTP00) | 1:67,680; 1:55,000; 1:31,000 | ARA000730020051, ARB55AM49010011 |
| Height of Land, Lac Mégantic | 3 Aug 1958 and 1958 (55AM49) | 1:55,000 | ARB55AM49030118 |

**Catalogue dates can be wrong.** The film edge of ARB55AM49010027 reads "7 JUN 58", but the catalogue says 23 Sep 1958. ARB593310610522 reads "27 MAY 60", but the catalogue says 1 May 1960. Trust the date printed on the film.

Frames covering each route point (pre-2000 film and declassified only, catalogue dates):
| Point | aerial_combin | Declassified (scan order) |
|---|---|---|
| Fort Western | 1940-10-11, 1956, 1960, 1973-77 | CORONA 1969-12-06; KH-9 1972, 1978, 1979 |
| Norridgewock | 1940-10-11, 1956, 1960, 1972-76 | CORONA 1969; KH-9 1971, 1976, 1978, 1979 |
| Carrying Place, Kennebec end | 1942-10-04, 1951-09-08, 1951-10-13, 1956, 1958, 1960 | CORONA 1965-03-31, 1969; KH-9 1971-79 |
| Portage 3 (pt 9) | 1942-10-04, 1951-10-13, 1956, 1958, 1960 | same |
| Portage 4 gap (pt 2) | 1951-10-13, 1956-05-07/14, 1958, 1960 | same |
| Bog Brook launch W1 (pt 5) and mouth (pt 7) | 1951-10-13, 1956-05-14, 1958, 1960 | CORONA DS1018-2095DF022 (1965-03-31), DS1108-1030DA011 (1969-12-06); KH-9 D3C1214-401465F027 (1978-09-07) |
| Old Flagstaff village | 1951-10-13, 1956-05-14, 1958, 1960-06-01 | same, plus KH-9 1979 |
| Eustis | 1956, 1958, 1960 | KH-7 DZB00401100014H003001 (1964-09-24) |
| Chain of Ponds | 1958, 1977, 1984 | KH-7 1964; CORONA 1965, 1969 |
| Height of Land, Lac Mégantic | 1958-08-03, 1984 | CORONA 1965, 1969; KH-9 |

## Frames requested for download
Requested on 25 Nov 2026 under the download label `arnold1775`, high and medium resolution (about 80 MB and 14-18 MB each). **Not yet received.** After more than an hour, all 16 products were still "Staging" at USGS. Another session's request on the same account (`powcamps`) was stuck the same way, so the hold-up is on the USGS side. When they are ready, fetch them with:
`uv run --with requests python arnold-1775/scripts/13_eros_download.py retrieve aerial_combin` (saves to `data/eros/frames/`, git-ignored).

| Entity ID | Date | Scale | Why |
|---|---|---|---|
| AR1AF0000050124 | 4 Oct 1942 | 1:43,100 | Last pre-flood frame going west along the carry: West Carry Pond to just short of the gap |
| ARA000730070294 | 13 Oct 1951 | 1:67,680 | Earliest frame over Bog Brook and the east end of the reservoir |
| ARA000730070295 | 13 Oct 1951 | 1:67,680 | Old Dead River village stretch |
| ARA000730070296 | 13 Oct 1951 | 1:67,680 | Old Flagstaff village |
| AR1VLV000020058 | 14 May 1956 | 1:33,000 | Bog Brook, larger scale |
| AR1VLV000020059 | 14 May 1956 | 1:33,000 | Bog Brook and W1, larger scale |
| AR1VLV000020062 | 14 May 1956 | 1:33,000 | Flagstaff village site |
| ARB593310610522 | 27 May 1960 (film) | 1:60,000 | W1 near frame centre |

The 800 px browse previews of all 30 pre-1980 frames over the drowned stretch are already in `data/eros/browse/`. Everything below was judged from those previews.

## What the frames show
Georeferenced against the 2024 lidar hillshade with a hand-picked GCP affine fit (`scripts/14_eros_georef.py`, GCPs in `scripts/eros_gcp/`). Outputs: `out/eros/*_browse_utm.png` + `.pgw` (UTM 19N, 5 m) and the comparison `out/06_west_end_1951_1956_air_photos.png`.
- **14 May 1956 (AR1VLV000020059):** fits to within 50 m on four GCPs (Long Falls Dam Road bend, the islet in the north arm, the head of the north arm, the point south of the bay). Its shoreline matches today's full-pool shoreline almost everywhere. **The reservoir was essentially full.** W1, W2, the Bog Brook mouth and the "one mile up" camp all lie in open water. A pale band of marsh or stumps shows along the east shore north of the trail end (points 3-4), where lidar now shows small islets. Nothing of the bog or the old channel is visible.
- **13 Oct 1951 (ARA000730070294):** a looser fit (64-338 m residuals; small scale and a tilted frame). It shows the same picture: the Bog Brook to Dead River stretch is under water a year after the dam closed, with the shoreline close to today's. The old tote road shows as a light line south of point 4.
- **4 Oct 1942 (AR1AF0000050124):** not georeferenced. It ends about 100 m east of the gap, so it shows the Carry Ponds and portage 3 before modern logging roads, but not the drowned ground.
- **So for the drowned stretch, EarthExplorer adds context but not evidence.** The early reservoir was not caught drawn down in any frame checked. The full scans (once staged) may show more at the shoreline, but they cannot see through 9-10 m of water.

## What could still show the pre-flood valley
- **Pre-1950 photos outside EarthExplorer.** Leads, not checked: USDA farm-program air photos of the late 1930s and 1940s (National Archives, Record Group 145, by county: Somerset and Franklin); Central Maine Power survey photos taken before the dam (the company or the Maine State Archives); Flagstaff and Dead River village photos at the Dead River Area Historical Society, Stratton.
- **A low-water frame.** Flagstaff's drawdown timing and depth were not checked. If some year left the old bog (1,109-1,120 ft) exposed against a full pool of about 1,146 ft, a frame from that window would be the one to find. The 1977-10-31 and 1958 frames are worth a look at full resolution for this reason.
- **Scan orders** (below).

## Scan orders worth placing (not placed)
- KH-9 **D3C1214-401465F027** (7 Sep 1978): Bog Brook to Flagstaff, possibly during late-summer drawdown, 2-4 ft stated resolution.
- CORONA **DS1018-2095DF022** (31 Mar 1965): the drowned stretch near the end of winter drawdown, likely under ice and snow, which can still show the shoreline.
- KH-7 **DZB00401100014H003001** (24 Sep 1964): Eustis to Chain of Ponds and the North Branch, the sharpest camera of the lot.
Ordering is done in EarthExplorer (or M2M `scene-list-add` plus an order). USGS states its own pricing and turnaround. Check those before ordering.
