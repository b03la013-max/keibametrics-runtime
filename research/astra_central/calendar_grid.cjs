// Fixed fictional inputs to the public pure-band function. No page access.
"use strict";
global.window = {};
const { __kmBands } = require("../../runtime/capture/keibabook_bands.js");
const inputs = {
  beforeNewYear:["20990105","12/30"], sameYear:["20981219","12/16"],
  at60:["20990105","11/06"], after60:["20990105","11/05"],
  sameDay:["20990105","1/05"], future:["20990105","1/07"],
  leap:["20960305","2/29"], leapOverflow:["20990305","2/29"],
  badDay:["20990305","2/30"], badMonth:["20990105","13/01"], zeroDay:["20990105","1/00"]
};
// Diagnostic only. The original extractor and valid labels are unchanged.
function valid(date8,shortDate) {
  const [month,day] = shortDate.split("/").map(Number);
  const year = Number(date8.slice(0,4)) - Number(month>Number(date8.slice(4,6)));
  const d = new Date(Date.UTC(year,month-1,day));
  return d.getUTCFullYear()===year && d.getUTCMonth()+1===month && d.getUTCDate()===day;
}
const results = {};
for (const [k,[date8,d]] of Object.entries(inputs)) {
  const [{h}] = __kmBands({date8,races:[{id:"SYNTHETIC",w:[[1,"TEST",null,[[d+" 美Ｗ",12.0]]]],s:[]}]});
  results[k]={raw:h[0].wspd,checked:valid(date8,d)?h[0].wspd:"INVALID_DATE"};
}
process.stdout.write(JSON.stringify(results)+"\n");
