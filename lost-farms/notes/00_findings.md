# Lost farms around Moosehead Lake: what the old maps show and what the lidar still holds

Done 2026-11-12. Desk work only. **Nothing here has been visited.** Every "footing", "cellar" or "wall" below is a shape in a 1 m lidar ground model. It needs eyes on the ground to confirm.

## How it was done
- Eight USGS 15-minute sheets were warped to UTM and cut into gridded crops. Six were read crop by crop: Moosehead Lake 1922, Brassua Lake 1923, Greenville 1951, the west part of First Roach Pond 1952, the lake part of North East Carry 1954, the north strip of The Forks 1907. Every building symbol or named place away from today's villages was listed: 75 candidates.
- Each candidate got a panel: 2024 lidar (600 m square), the old-map crop, and current USGS imagery. Panels are in `out\panels\`.
- The best ones were cut again at 300–500 m and annotated. Those are in `out\`.
- Land status is a point test against the state's public "Maine Conserved Lands" layer. It is not a title search. The layer's access field says "Contact landowner" for every parcel here.
- Names were looked up in the 1899 *Carleton's Pathfinder and Gazetteer* (full text on archive.org) and by archive.org full-text search.

Positions are WGS84, read off the lidar, good to about 10 m. The old sheets are only good to 50–150 m, so a lidar feature within 100 m of a map symbol counts as a match.

Labels: **Solid** = plain in the lidar and matched to an old map. **Probable** = fits, one link unproven. **Lead** = worth a look, not established.

## Ranked finds

### 1. Deer Head Farm, North Bay (Days Academy Grant) — Solid
- **Old map.** 1922 Moosehead Lake sheet: a building on the shore road here, two more 500 m south. 1957 sheet: the name "Deer Head Farm" printed on a long shore clearing, no building symbols left.
- **Lidar.** Three rimmed footings in a row on the terrace above the shore, 40–50 m apart:
  - 45.73521, -69.72112: about 12 × 15 m.
  - 45.73485, -69.72134: the largest, about 25 × 15 m, with a pit inside.
  - 45.73449, -69.72176: about 15 × 20 m, with a pit.
  - Two round rimmed pits 6 m across (45.73538, -69.72146 and 45.73534, -69.71948). Wells are one reading.
  - A dead-straight ditch or fence line 75 m long (45.73417, -69.72110). The old shore road runs below as a bench.
- **South part (Lead).** 500 m south, where the 1922 map draws two buildings: a horseshoe hollow 30 m wide (45.73002, -69.72242), a steep pit 15 m across beside it, and a raised platform about 12 × 20 m (45.72943, -69.72239). These may be barn cuts or later gravel pits.
- **Who.** The 1899 Kineo House advertisement sold a "drive of five miles along the grand old lake" by buckboard to "Deer Head Farm", the end of the carriage road. A 1971 memoir of a Greenville doctor names it as a landmark on the winter ice road to Kineo. Owner not found. Decade: 1890s to 1920s at least.
- **Today.** Imagery shows the clearing still open, with no building on the footings.
- **Access.** A gravel road reaches the clearing from the east (road end about 45.73403, -69.72144). The footings are 50–150 m north of it. Whether that road is gated was not checked. By water it is 6 km from Kineo.
- **Land.** State public land (Bureau of Parks and Lands, Days Academy unit) by the point test.
- **Files.** `out\01_deer_head_farm_lidar.png`, `out\01_deer_head_farm_map.png`, `out\01b_deer_head_south_lidar.png`, `out\01b_deer_head_south_map.png`.

### 2. Farmstead on the old road west of East Shirley Bog (Shirley) — Solid as a farm, name unknown
- **Old map.** 1951 Greenville sheet: one building in a small clearing where the improved road north from Shirley Mills ends.
- **Lidar.** A ring pit 12 m across with a raised rim (45.39220, -69.63626). A second rimmed pit across the road (45.39196, -69.63663). Two parallel stone walls 8–10 m apart lining a lane for 150 m (45.39199, -69.63583). Another wall 120 m east (45.39278, -69.63443). A levelled oval field 60 m across (45.39169, -69.63467).
- **Reading.** A hill farm with its lane, walls, well or small cellar, and fields. The clearest farm pattern in this pass.
- **Who.** Not found. The 1883 Colby atlas and the Shirley census pages were not searched.
- **Today.** Imagery shows a small clearing still open. I could not tell whether a camp stands in it.
- **Access.** The present woods road passes 20 m from the ring pit. It is about 2.5 km north of Shirley Mills. Road status not checked.
- **Land.** Not in the conserved-lands layer. Treat as private.
- **Files.** `out\02_shirley_bog_road_farm_lidar.png`, `out\02_shirley_bog_road_farm_map.png`.

### 3. Tenmile Swing (Tomhegan Twp) — Probable
- **Old map.** 1923 Brassua Lake sheet: the name "Tenmile Swing" and two buildings on the west side of the tote road from the Moose River north toward Seboomook.
- **Lidar.** One crisp rectangular pit about 12 × 9 m with a spoil rim on its downhill side (45.74750, -69.87523), 15 m west of today's haul road, which follows the tote road. An old track loops behind it.
- **Reading.** A cellar or root cellar of the tote-road stopping place. A later borrow pit cannot be ruled out; that is the unproven link.
- **Who.** Nothing found in print. A "swing" was a tote-team changeover. The spot is about ten miles by road from Kineo Station; that reading of the name is mine.
- **Access.** Roadside. Road ownership and gates not checked.
- **Land.** Not in the conserved-lands layer. Private timberland.
- **Files.** `out\03_tenmile_swing_lidar.png`, `out\03_tenmile_swing_map.png`.

### 4. Tarratine station ground (Taunton and Raynham) — Probable
- **Old map.** 1923: "Tarratine" on the Canadian Pacific, three or four buildings just south of the track.
- **Lidar.** A sharp rectangular cut about 18 × 8 m with a small annex (45.61683, -69.84665). A round pit 5 m across (45.61697, -69.84725). A mound and hollow 40 m south-west. A borrow pit 80 m across (45.61602, -69.84639).
- **Who.** The post office was first called Askwith. The 1899 guide tells sportsmen to leave the train at "Asquith station" and take a team five miles to Milliken Farm (find 6). The straight-line distance between the two lidar sites is 8.2 km, which fits.
- **Today.** OpenStreetMap shows three buildings within 250 m, Tarratine Road, the highway (Jackman Road, Route 6/15) and the working railway.
- **Access.** 60 m south of the highway. Stay off the track.
- **Land.** Not in the conserved-lands layer. Likely private lots. Look from the road unless permission is had.
- **Files.** `out\04_tarratine_station_lidar.png`, `out\04_tarratine_station_map.png`.

### 5. Somerset Junction (Sapling Twp) — Probable
- **Old map.** 1923: "Somerset Junction / Tarratine PO", ten or more buildings north of the crossing of the Canadian Pacific and the Somerset Railway.
- **Lidar.** A double pit 8 m across (45.60869, -69.79929). A dug hollow 20 × 8 m (45.60902, -69.80085). A square raised platform 18 m across (45.60802, -69.80068), which may carry a camp today. The abandoned Somerset grade leaves north-east as a bank and ditch (45.60831, -69.79876).
- **Who.** Railway people, 1906 to 1933, the life of the Somerset line to Kineo. No names found.
- **Today.** Imagery shows two or three roofs near the tracks.
- **Access.** Road route not worked out. The Canadian Pacific line is active.
- **Land.** Moosehead Region Conservation Easement by the point test, with private camp lots likely inside it.
- **Files.** `out\05_somerset_junction_lidar.png`, `out\05_somerset_junction_map.png`.

### 6. Milliken Farm (Misery Twp) — Probable
- **Old map.** 1923: "Milliken Farm", three buildings on Churchill Stream.
- **Lidar.** The site is certain; the remains are faint. A round pit 6 m across (45.54950, -69.88463). Parallel ridges 80 m long, like plough lands (45.54829, -69.88538). A line of stone piles (45.54816, -69.88726). No clear cellar at the mapped building spot (45.54843, -69.88449). Modern gravel pits lie 80 m east.
- **Who.** Charles A. Milliken of Augusta advertised the "Milliken Farm Sporting Lodge" in 1899: "a large farm, cleared by extensive lumbering operations", six miles by buckboard from Asquith station, with "a famous spring of water". The round pit could be that spring box or a well. That is a guess.
- **Access.** Somerset Road, a gravel haul road, passes 60 m away.
- **Land.** Moosehead Region Conservation Easement (Forest Society of Maine holds it).
- **Files.** `out\06_milliken_farm_lidar.png`, `out\06_milliken_farm_map.png`.

### 7. Folsom Farm and the shore wall south of it (Days Academy Grant) — Solid as a farm, but still in use
- **Old map.** 1954 North East Carry sheet: "Folsom Farm", four buildings in a clearing. The 1922 sheet stops just south of it.
- **Lidar.** A sharp rectangular basin about 28 × 18 m (45.75834, -69.69771). Rock rows along old field edges (45.75754, -69.69721 and 45.75835, -69.69604, the second 110 m long). One kilometre south, behind a shore camp, another rock row 150 m long (45.74897, -69.70659).
- **Who.** Levi S. Folsom, registered guide, 1899: "Fishermen and hunters boarded at farm house, 6 miles from Kineo." A 1908 New York State Museum report lists fossils from "the Folsom farm about 7 miles north" of Kineo.
- **Today.** The field is still open and OpenStreetMap shows three buildings. This is a lived-in place, not a ruin.
- **Access.** On the shore road 2.6 km north of Deer Head Farm.
- **Land.** State public land by the point test. The buildings suggest a lease or inholding. Not checked.
- **Files.** `out\07_folsom_farm_lidar.png`, `out\07_folsom_farm_map.png`.

### 8. Penobscot Farm (T3 R15) — Probable
- **Old map.** 1954: "Penobscot Farm", two buildings in a clearing on the road from North East Carry to the West Branch.
- **Lidar.** A rectangular platform cut into the slope, about 30 × 12 m (45.89278, -69.61139). The farm road, raised and ditched, runs to the river landing (45.89200, -69.61251). Field drains to the west.
- **Who.** A 2001 Chesuncook memoir names "Penobscot Farm landing" as the put-in on the West Branch. Builder and dates not found.
- **Today.** Imagery shows the old field growing in. No building seen.
- **Access.** Roadside. Gate and fee status not checked.
- **Land.** Not in the conserved-lands layer at the point tested.
- **Files.** `out\08_penobscot_farm_lidar.png`, `out\08_penobscot_farm_map.png`.

### 9. Ronco Cove (Spencer Bay Twp) — Lead
- **Old map.** 1922: two buildings at the end of a road above "Ronco Cove".
- **Lidar.** A round rimmed pit 6 m across beside the woods road (45.68028, -69.64344). A shallow rimmed hollow 25 m across next to it (45.68004, -69.64386). A pit in a mound 150 m south (45.67869, -69.64416). The ground is bouldery, so natural hollows are possible.
- **Who.** The Moosehead Historical Society says the lakeside Ronco Farm cut 600 cords of hardwood a year for the steamboats before 1884. The 1899 guide lists two Ronco guides.
- **Access.** A woods road passes through. Route not worked out.
- **Land.** Moosehead Region Conservation Easement.
- **Files.** `out\09_ronco_cove_lidar.png`, `out\09_ronco_cove_map.png`.

### 10. Meadow on Misery Stream (Misery Twp) — Lead
- **Old map.** 1923: three buildings on the stream road, 2.5 km up from Depot Camp.
- **Lidar.** An oval rimmed mound 25 m across (45.56771, -69.92638). A rectangular pit 8 m across (45.56882, -69.92669). Curved banks that may be ditches or old stream channels.
- **Today.** The meadow is still open. A gravel road passes 80 m east.
- **Who.** Not found. Probably a lumber-company hay farm or camp.
- **Land.** Moosehead Region Conservation Easement.
- **Files.** `out\10_misery_stream_meadow_lidar.png`, `out\10_misery_stream_meadow_map.png`.

### 11. Masterman School (Sandbar Tract) — Lead, private
- **Old map.** 1922: "Masterman School", three or four buildings at a road end on the shore.
- **Lidar.** A faint rectangular outline about 12 × 18 m in the field (45.62765, -69.70332). A ring ditch round a knoll beside it. The school symbol plots about 140 m north (45.62892, -69.70316), on knobby ground with nothing clear.
- **Who.** George L. Masterman, registered guide, Moosehead post office, 1899.
- **Today.** A working property. OpenStreetMap shows three buildings and "Masterman Farm Road", marked private.
- **Access.** None without permission. It can be seen from the water.
- **Files.** `out\11_masterman_school_lidar.png`, `out\11_masterman_school_map.png`.

## Every candidate checked
"Today" is what the current imagery showed. "Not kept" means buildings stand there now. "Dud" means nothing was seen at 1 m.

| ID | Name | Old map | Lat, lon | Today (imagery) | Lidar verdict | Land (point test) |
|---|---|---|---|---|---|---|
| c01 | Masterman School | Moosehead Lake 1922: named school with 3-4 buildings at road end on shore | 45.62883, -69.70329 | Occupied private farm lot | Faint 12 x 18 m outline in the field. Ranked 11 (Lead) | Not in conserved-lands layer |
| c02 | Sandbar Tract shore south of school | Moosehead Lake 1922: 4-5 buildings strung along shore | 45.62253, -69.70359 | Occupied camp lots | Not kept | Not in conserved-lands layer |
| c03 | Days Academy shore A (road head) | Moosehead Lake 1922: building where the tote road meets the shore | 45.74896, -69.70814 | Camp on the shore today | 150 m rock row in the woods behind. See find 7 | State public land (Days Academy) |
| c04 | Days Academy shore B | Moosehead Lake 1922: building on shore | 45.73493, -69.72171 | Open clearing, no building | Deer Head Farm. Ranked 1 (Solid) | State public land (Days Academy) |
| c05 | Days Academy shore C | Moosehead Lake 1922: two buildings on shore | 45.72979, -69.72229 | Open clearing, no building | Two steep hollows and a platform. Find 1, south part (Lead) | State public land (Days Academy) |
| c06 | Days Academy shore D | Moosehead Lake 1922: building on shore under Shaw Mtn | 45.72252, -69.71898 | Occupied camps on the shore | Not kept | Not in conserved-lands layer |
| c07 | North Bay / Frog Pond | Moosehead Lake 1922: two buildings by road east of Kineo neck | 45.70165, -69.71717 | Woods | Nothing at 1 m. Dud | State public land (Days Academy) |
| c08 | Spencer Stream outlet | Moosehead Lake 1922: two buildings on stream below Spencer Pond | 45.73310, -69.56617 | Modern gravel pad on the spot | Dud | Moosehead Region Conservation Easement |
| c09 | Spencer Bay east shore | Moosehead Lake 1922: building at road end on shore | 45.71065, -69.55566 | Gravel landing, recent cut | Nothing old seen. Dud | Not in conserved-lands layer |
| c10 | Moody Islands | Moosehead Lake 1922: building on west end of island | 45.67561, -69.70785 | Island with camps | Island missing from the 1 m DEM. Could not check | Not in conserved-lands layer |
| c11 | Sandbar Tract north shore west | Moosehead Lake 1922: three buildings on shore east of West Outlet | 45.65707, -69.72199 | Occupied camps | Not kept | Not in conserved-lands layer |
| c12 | Sandbar Tract north shore east | Moosehead Lake 1922: buildings on shore | 45.65444, -69.71105 | Woods | Two small pits on the bank only. Dud | Not in conserved-lands layer |
| c13 | Sandbar Island | Moosehead Lake 1922: cluster of 5 buildings on north tip | 45.65095, -69.69176 | Occupied, dug boat basin | Not kept | Not in conserved-lands layer |
| c14 | Big Dry Point | Moosehead Lake 1922: building on point | 45.66455, -69.67652 | Woods | Nothing seen. Dud | State public land (east shore) |
| c15 | Ronco Cove | Moosehead Lake 1922: two buildings at road end | 45.67869, -69.64330 | Woods, woods road | Pits near the old road end. Ranked 9 (Lead) | Moosehead Region Conservation Easement |
| c16 | Ronco Cove inland dot | Moosehead Lake 1922: single dot in woods | 45.67860, -69.65935 | Woods | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c17 | Stevens Point | Moosehead Lake 1922: cluster of 7-8 buildings at road end | 45.65688, -69.59877 | Occupied private point | Boat basin and a 250 m rock row. Not kept | Not in conserved-lands layer |
| c18 | Capens (Deer Island) | Moosehead Lake 1922: named hotel landing with buildings and road | 45.59271, -69.64655 | Occupied camps | Old road trace only. Not kept | Not in conserved-lands layer |
| c19 | Lambert Island | Moosehead Lake 1922: building | 45.59631, -69.64787 | Shore tip | Nothing seen. Dud | Not in conserved-lands layer |
| c20 | Sugar Island west shore | Moosehead Lake 1922: two buildings on shore | 45.60175, -69.64076 | Woods | Nothing seen. Dud | Not in conserved-lands layer |
| c21 | Lily Bay Twp inland pair | Moosehead Lake 1922: two dots beside tote road | 45.63178, -69.56143 | Woods beside haul road | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c22 | Lily Bay north shore | Moosehead Lake 1922: building on shore | 45.60696, -69.53797 | Woods, camps nearby | Bouldery ground, nothing clear. Dud | Not in conserved-lands layer |
| c23 | Sugar Island east shore | Moosehead Lake 1922: three buildings under the cliff | 45.59311, -69.57117 | Steep wooded shore | Nothing seen. Dud | Not in conserved-lands layer |
| c24 | Lily Bay (village and House) | Moosehead Lake 1922: named place with buildings and wharf road | 45.60196, -69.50945 | Occupied village | Not kept | Not in conserved-lands layer |
| c25 | Lily Bay South Brook | Moosehead Lake 1922: buildings at brook mouth | 45.59367, -69.51092 | Occupied camps | Not kept | Not in conserved-lands layer |
| c26 | Deer Island east shore | Moosehead Lake 1922: building on shore | 45.56695, -69.66573 | Woods | Nothing at the spot. Dud | Not in conserved-lands layer |
| c27 | Sugar Island landing (Beaver Cove side) | Moosehead Lake 1922: two buildings by named steamer stop | 45.57153, -69.56775 | State park campground | Nothing old picked out. Dud | Lily Bay State Park |
| c28 | Beaver Cove shore | Moosehead Lake 1922: three buildings on shore | 45.55804, -69.56505 | Occupied lots | Not kept | Not in conserved-lands layer |
| c29 | Tussle Lagoon road | Moosehead Lake 1922: building on Lily Bay road | 45.58305, -69.51120 | Occupied | Not kept | Not in conserved-lands layer |
| c30 | Fitzgerald (Mountain View) Pond | Moosehead Lake 1922: two buildings beside road south-west of pond | 45.51586, -69.70418 | Working fields and buildings | Ring pit 10 m in a field. Not kept | Not in conserved-lands layer |
| c31 | East Outlet inland dot A | Moosehead Lake 1922: single dot in woods | 45.56784, -69.71252 | Woods | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c32 | East Outlet inland dot B | Moosehead Lake 1922: single dot in woods | 45.56465, -69.70351 | Woods | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c33 | Moose Island (Harfords Pt) | Moosehead Lake 1922: three buildings on east shore | 45.50555, -69.62021 | Wooded island tip | Nothing seen. Dud | Not in conserved-lands layer |
| c34 | Farm Island south end | Brassua Lake 1923: three buildings on south tip | 45.71484, -69.76514 | Wooded, no building in imagery | Island missing from the 2024 DEM; 2016 DEM too coarse. Could not check. Map-only lead | State park property (Farm Island) |
| c35 | Tenmile Swing | Brassua Lake 1923: named stop with two buildings on tote road | 45.74780, -69.87615 | Woods beside haul road | Tenmile Swing. Ranked 3 (Probable) | Not in conserved-lands layer |
| c36 | BM 1122 building | Brassua Lake 1923: building on trail north of Brassua Stream | 45.73440, -69.88623 | Woods | Modern ditching only. Dud | Not in conserved-lands layer |
| c37 | Farm Dam | Brassua Lake 1923: named dam with building on Brassua Stream | 45.72419, -69.90238 | Edge of Brassua flowage | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c38 | Brassua Stream building | Brassua Lake 1923: building on stream trail | 45.72113, -69.92495 | Woods and gravel | Nothing certain. Dud | Moosehead Region Conservation Easement |
| c39 | South Branch dam | Brassua Lake 1923: dam and pond on South Branch | 45.71867, -69.97207 | Stream meadow | No dam bank seen. Dud | Moosehead Region Conservation Easement |
| c40 | Poplar Ripps | Brassua Lake 1923: named place with two buildings | 45.70015, -69.86924 | Under Brassua Lake | Drowned. Dud | Not in conserved-lands layer |
| c41 | Baker Brook Point | Brassua Lake 1923: three buildings on point | 45.72771, -69.79192 | Occupied camps | Not kept | Not in conserved-lands layer |
| c42 | Page Camp | Brassua Lake 1923: named camp on Brassua Lake before the 1927 dam | 45.66222, -69.82540 | Brassua shore, eroded | Drowned or washed. Dud | Not in conserved-lands layer |
| c43 | Woods Camp | Brassua Lake 1923: named camp at south end of Brassua Lake | 45.64431, -69.81230 | Brassua shore | Drowned or washed. Dud | Not in conserved-lands layer |
| c44 | Moose River north inland pair | Brassua Lake 1923: two buildings on trail north of river | 45.68399, -69.80106 | Modern gravel pits | Site dug away. Dud | Not in conserved-lands layer |
| c45 | Long Pond Dam | Brassua Lake 1923: named dam on Moose River with buildings | 45.61745, -69.96711 | Road bridge on the dam site | Abutment banks only. Not kept | Moosehead Region Conservation Easement |
| c46 | Misery Stream road BM 1192 | Brassua Lake 1923: three buildings on stream road | 45.56765, -69.92653 | Open stream meadow | Rimmed mound, pit, curved banks. Ranked 10 (Lead) | Moosehead Region Conservation Easement |
| c47 | Depot Camp | Brassua Lake 1923: named camp with two buildings | 45.58871, -69.90444 | Modern gravel pit | Site dug away. Dud | Moosehead Region Conservation Easement |
| c48 | Misery Ridge dot | Brassua Lake 1923: single dot on ridge | 45.58942, -69.87176 | Woods | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c49 | BM 1096 buildings | Brassua Lake 1923: three buildings on trail | 45.56467, -69.87112 | Woods beside haul road | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c50 | Tarratine station | Brassua Lake 1923: named CP station with 3-4 buildings | 45.61705, -69.84718 | Woods between highway and railway, camps near | Tarratine. Ranked 4 (Probable) | Not in conserved-lands layer |
| c51 | Somerset Junction / Tarratine PO | Brassua Lake 1923: rail junction settlement of 10+ buildings | 45.60884, -69.80025 | Woods, a few camps | Somerset Junction. Ranked 5 (Probable) | Moosehead Region Conservation Easement |
| c52 | Warren Camp | Brassua Lake 1923: named camp at pond | 45.54322, -69.96392 | Woods by pond | Nothing clear. Dud | Moosehead Region Conservation Easement |
| c53 | Misery Pond north | Brassua Lake 1923: building near pond inlet | 45.54160, -69.94275 | Woods | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c54 | Lanigan Dam | Brassua Lake 1923: named dam with building on Chase Stream | 45.50680, -69.92707 | Woods, stream | Possible bank at the stream. Lead, not examined closely | Moosehead Region Conservation Easement |
| c55 | Milliken Farm | Brassua Lake 1923: named farm with three buildings | 45.54809, -69.88457 | Woods beside haul road | Milliken Farm. Ranked 6 (Probable) | Moosehead Region Conservation Easement |
| c56 | Misery BM 1180 pair | Brassua Lake 1923: two buildings on trail | 45.53291, -69.90444 | Woods | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c57 | Chase Stream Twp cluster | Brassua Lake 1923: three buildings on trail | 45.51464, -69.88110 | Woods | One 10 m ringed mound 60 m off. Weak lead | Moosehead Region Conservation Easement |
| c58 | Indian Pond head (BM 948) | Brassua Lake 1923: cluster at West Outlet mouth | 45.55361, -69.78255 | Under Indian Pond | Drowned. Dud | Not in conserved-lands layer |
| c59 | Marrs siding | Brassua Lake 1923: named siding with building | 45.55754, -69.79952 | Flowage edge | Railway grade only. Dud | Not in conserved-lands layer |
| c60 | Misery siding | Brassua Lake 1923: named siding | 45.52273, -69.82207 | Flowage edge | Railway grade only. Dud | Not in conserved-lands layer |
| c61 | Big Squaw Mtn trail cabin | Greenville 1951: building on lookout trail | 45.47757, -69.71074 | Steep woods | Coarse ground model, nothing seen. Dud | State public land (Little Moose) |
| c62 | Shirley Bog north | Greenville 1951: building by trail at bog head | 45.39236, -69.66049 | Woods | Nothing seen. Dud | Not in conserved-lands layer |
| c63 | East Shirley Bog west clearing | Greenville 1951: building in clearing on road | 45.39160, -69.63557 | Small clearing on old road | Farmstead. Ranked 2 (Solid) | Not in conserved-lands layer |
| c64 | Goodell Brook trail buildings | Greenville 1951: three buildings on trail | 45.32748, -69.51707 | Woods | Nothing clear. Dud | Not in conserved-lands layer |
| c65 | Bunker Ponds | Greenville 1951: building | 45.32526, -69.58442 | Woods | Nothing seen. Dud | Not in conserved-lands layer |
| c66 | Roach River BM 1263 | First Roach Pond 1952: two buildings at trail junction | 45.68631, -69.46514 | Modern road junction | Nothing seen. Dud | Moosehead Region Conservation Easement |
| c67 | Roach River north bank | First Roach Pond 1952: two buildings on river | 45.67600, -69.45376 | Woods on river | Nothing seen. Dud | State wildlife management area |
| c68 | Lily Bay State Fish Hatchery | First Roach Pond 1952: named hatchery | 45.61466, -69.48546 | Woods beside Lily Bay Road | Parallel channels 150 m long by the brook. Lead (raceways or natural) | Moosehead Region Conservation Easement |
| c69 | Folsom Farm | North East Carry 1954: named farm with 4 buildings in clearing | 45.75757, -69.69822 | Clearing with buildings in use | Folsom Farm. Ranked 7 (Solid, but occupied) | State public land (Days Academy) |
| c70 | Ogontz | North East Carry 1954: named place with buildings along shore | 45.82004, -69.71316 | Occupied camps | Not kept | Not in conserved-lands layer |
| c71 | Big W point | North East Carry 1954: buildings on point | 45.84619, -69.70512 | Woods | Nothing seen. Dud | Not in conserved-lands layer |
| c72 | Penobscot Farm | North East Carry 1954: named farm clearing with buildings | 45.89217, -69.61290 | Old field growing in | Penobscot Farm. Ranked 8 (Probable) | Not in conserved-lands layer |
| c73 | Northeast Cove clearing | North East Carry 1954: three buildings in shore clearing | 45.85570, -69.61726 | Occupied camps | Not kept | Not in conserved-lands layer |
| c74 | Squirtgun Dam | The Forks 1907: named dam on Indian Stream | 45.46763, -69.78545 | Beaver meadow | No dam bank seen. Dud | Moosehead Region Conservation Easement |
| c75 | Indian Pond old dam and camp | The Forks 1907: named dam and camp at old outlet | 45.49556, -69.84407 | Under Indian Pond | Drowned. Dud | Not in conserved-lands layer |

## Notes on the known names
- **Deer Island, Capens, Sugar Island, Lily Bay, Stevens Point, Sandbar Island, Baker Brook Point, Ogontz:** all have camps or houses today. Not walk-to ruins.
- **Farm Island** (state park property): the 1923 map draws three buildings on the south tip. The 2024 1 m DEM leaves the whole island out as water. The 2016 DEM has it, but the ground model is too coarse to show anything. Map-only lead at about 45.71484, -69.76514.
- **Moody Islands:** also missing from the DEM.
- **Brassua Lake camps** (Page Camp, Woods Camp, Poplar Ripps, Farm Dam): drowned or washed when the lake was raised. An A. H. Woods of Askwith is listed for these townships in the 1912 Maine Forestry District report; he may be the Woods of Woods Camp.
- **Indian Pond:** the 1907 dam and camp, the cluster at the head of the pond, and Marrs and Misery sidings are under the flowage or at its edge. Only the railway grade shows.
- **Kokadjo and Roach River:** the two map sites on the river below the dam show nothing.
- **Lily Bay hatchery** (1952 map): parallel channels 150 m long beside the brook at about 45.61466, -69.48546. They could be raceways or natural. Not examined closely.
- **Blair Farm, Socatean, Squaw Brook, Burnt Jacket, West Outlet camps:** no building symbol away from present camps was found on the sheets read, or the area was not reached.

## What was not covered
- **Sheets not read:** Long Pond 1924, Seboomook Lake 1954 (only one tile), Ragged Lake 1954, Sebec Lake 1950, Pierce Pond, Kingsbury. They are downloaded in `sources\topo\`; Long Pond and Seboomook are tiled.
- **Parts of sheets not read:** the east two-thirds of First Roach Pond (Kokadjo east, the Roach ponds); the north and east of North East Carry (Lobster Lake, the West Branch above Penobscot Farm); the south two-thirds of The Forks; the bottom row of Greenville (Monson side).
- **Editions not compared:** only one edition per sheet was read. Earlier Greenville-area mapping (before 1951) does not exist at this scale in the USGS collection.
- **Who lived there:** the 1883 Colby atlas, census pages, *The Northern*, Farrar and Hubbard were not searched. Only the 1899 Carleton guide was read in full text.
- **Today's buildings:** judged from imagery by eye. The OpenStreetMap lookup returned data for five sites and failed or came back empty for the rest.
- **Land and access:** one point per site against the state layer. No parcel, lease, gate or road-fee check.
- **Lidar limits:** water is flattened, Farm Island and the Moody Islands are missing, and thick spruce gives a coarse ground model. A blank result is not proof that nothing is there.

## Files
- `sources\candidates.csv`: the 75 candidates with UTM positions. `out\land_status.csv`: the land point test. `out\osm_context.txt`: OpenStreetMap lookups.
- `sources\texts\carleton_1899.txt`: the 1899 guide. `sources\archive_fts_1.txt`, `archive_fts_2.txt`: archive.org search hits.
- `out\panels\`: one panel per candidate, plus contact sheets. `out\zoom\`: working zooms. `out\tiles\`: gridded old-map crops.
- Scripts `01`–`09` in `scripts\`, run with `uv run --with ...` as each docstring says.
