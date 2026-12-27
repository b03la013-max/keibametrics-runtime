# EXT ラベルの入力と発走前に取れるか（B5 n257・証拠のみ）

コード sha256 268f88edfb2ab444。ラベル 45、朝版で揃う 27、人気が要る 13、馬体重が要る 5、同日の前のレースが要る 1。
人気は学習では確定人気、本番では凍結時の人気（朝版はふつう無し）。

| ラベル | 入力 | 最も遅い | 朝版 | 学習と本番の差 |
|---|---|---|---|---|
| AGED | date | CARD | ○ | - |
| BMONTH | age, birth, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| BWPCT | HISTORY, bw | WEIGHT | × | announced about 1 hour before post; the morning edition has none |
| BWSZ | HISTORY, bw, sex | WEIGHT | × | announced about 1 hour before post; the morning edition has none |
| CLASS | HISTORY, cls | CARD | ○ | - |
| CLSFIN | HISTORY, lvl | CARD | ○ | - |
| DAYBIAS | HISTORY, daybias | SAME_DAY | × | training uses every earlier race of the day; live only those settled before freeze |
| DEBINF | field_has_debut | CARD | ○ | - |
| DEBUT | HISTORY | HISTORY | ○ | - |
| DEBUTX | HISTORY, pop, sex | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| DIRECT | HISTORY, distance, venue | CARD | ○ | - |
| FAVAGE | HISTORY, age, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVAWAY | HISTORY, pop, venue | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVFRAME | HISTORY, frame_no, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVGOING | HISTORY, going, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVH2H | h2h, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVJRADIRT | jra_starts | CARD | ○ | - |
| FAVLIGHT | bw, field_bws, pop | MARKET | × | announced about 1 hour before post; the morning edition has none; training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVLOAD | HISTORY, load, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVRST | HISTORY, date, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVSLOW | HISTORY, distance, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAVWET | HISTORY, going, pop | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FAV_DANGER | HISTORY, date, distance, frame_no, jockey, pop, venue | MARKET | × | training uses the final popularity; live uses the popularity at freeze (morning: usually none) |
| FORMAGE | HISTORY, date | CARD | ○ | - |
| GOODBW | HISTORY, bw | WEIGHT | × | announced about 1 hour before post; the morning edition has none |
| GOROT | HISTORY, distance, going | RACE_DAY | ○ | - |
| INTV | HISTORY, date | CARD | ○ | - |
| JCHG | HISTORY, jockey | CARD | ○ | - |
| KAME | sire | CARD | ○ | - |
| KAME3 | sire | CARD | ○ | - |
| LAYOFF | date | CARD | ○ | - |
| LEAD | HISTORY | HISTORY | ○ | - |
| LEADCLASH | HISTORY, field_front_n | CARD | ○ | - |
| LEADX | HISTORY | HISTORY | ○ | - |
| MOVE | HISTORY, venue | CARD | ○ | - |
| MPA | HISTORY | HISTORY | ○ | - |
| NKSIRE | sire, venue | CARD | ○ | - |
| PREV3F | HISTORY | HISTORY | ○ | - |
| PREVLC | HISTORY | HISTORY | ○ | - |
| REST2 | HISTORY, bw, date | WEIGHT | × | announced about 1 hour before post; the morning edition has none |
| ROUTE | HISTORY, venue | CARD | ○ | - |
| SEASEX | date, sex | CARD | ○ | - |
| SHFR | HISTORY, distance | CARD | ○ | - |
| SPECIAL | special | CARD | ○ | - |
| WEATHER | HISTORY, weather | RACE_DAY | ○ | - |
