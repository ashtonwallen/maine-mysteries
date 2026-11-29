<!-- public -->
# maine-mysteries

Desk research on places in Maine whose locations are lost or disputed, worked from free lidar, old maps, air photos and digitised records. Nothing has been checked on the ground unless a note says so, and nothing is dug or collected.

| Folder | Question | Status |
|---|---|---|
| `arnold-1775` | Where exactly did Benedict Arnold's 1775 march to Quebec go, especially around the Great Carrying Place? | In progress. Building an inventory of every USGS air and satellite photo along the route. The expedition's log hospital was already found by the Arnold Expedition Historical Society in 2011, so it was dropped |
| `lost-farms` | Where were the farms, schools, logging camps and stations around Moosehead Lake that have since disappeared? | First pass done. 75 candidates checked against lidar and old maps, and the 11 most promising ranked |
| `pow-camps` | Where were the WWII German prisoner-of-war camps at Spencer Lake and Seboomook? | On hold until the 1951 and 1959 air photos are available. The current lead is a "Hobbstown Depot Camp" at the head of Fish Pond, which is on the 1958 map but not the 1932 one. Lidar shows gravel pits there now |
| `crash-scars` | Where did the B-52G from Loring Air Force Base crash on 4 Sep 1969? | Still open. See below |

`shortlist.md` is the longer list these were picked from, with notes on why each idea was or wasn't worth pursuing.

## Loring B-52 crash

A B-52G lost all four engines on one side during takeoff from Loring Air Force Base on 4 September 1969 and crashed into a bog about three miles north of the base. Seven of the crew were killed. The crash site hasn't been published.

A cleared patch in 1975 air photos, about 12,570 ft past the north end of the runway, looked like a match at first. It's more likely the site of a KC-135A tanker that crashed in 1965, which accident records put 12,650 ft north of the runway and which was found and documented in 2009. Newspaper accounts of the B-52 crash put it farther out, so the search has moved to about 4.5 to 5 km past the runway. A 1965 spy-satellite photo taken before the B-52 crash would show whether the patch was already there, but it's only available as a paid scan.

## Data

Lidar tiles, orthophotos, scanned maps and air photos aren't in the repo because of their size. `DATA.md` and `data-manifest.csv` list every file used, with its size and SHA-256 hash, and the notes say where each one came from.

A few lidar helper scripts mentioned in the notes belong to another project and aren't included.

## Ground rules

Sensitive places such as burial grounds and petroglyph sites are only mentioned in general terms, and their locations aren't published. Anything that's still a guess is labelled as a lead.

Worked on with AI tools.

## License

Code is MIT. Text and notes are CC BY 4.0.
