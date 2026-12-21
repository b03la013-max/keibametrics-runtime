// Run in Node on fabricated dates and clocks only. No page read, browser or network.
"use strict";
global.window = {};
const { __kmBands } = require("../../runtime/capture/keibabook_bands.js");
const positions = Array.from({length:121}, (_,i) => (80+i)/10);
function speeds(label, day="20990110", date="1/7") {
  const entries = positions.map((v,i)=>[i+1, "TEST", null, [[date+" "+label,v]]]);
  const [{h}] = __kmBands({date8:day,races:[{id:"SYNTHETIC",w:entries,s:[]}]});
  if (h.length !== positions.length) throw Error("Row count differs");
  return h.map(t=>t.wspd);
}
const grid = Object.fromEntries(["栗ＣＷ","美Ｗ","栗坂","美坂","栗Ｐ","美Ｐ"].map(label=>[label,speeds(label)]));
const year = speeds("美Ｗ","20990104","12/31");
const longLabel = speeds("美浦W");
const count = a => a.filter(k=>k===null).length;
if ([...Object.values(grid)].some(g=>count(g))) throw Error("Band missing in positive control");
process.stdout.write(JSON.stringify({grid,yearless_missing:count(year),expanded_label_missing:count(longLabel)})+"\n");

