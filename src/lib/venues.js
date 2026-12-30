const venues = [['ASE','A*',279],['FSE','A*','?by=all&search=software+engineering&source=ICORE2026&sort=arank'],['ICSE','A*',1209],['ICST','A',1221],['ISSTA','A',1412],['SPLC','B',2282],['SSBSE','B',2283]];
// Conference rankings never change the track or status of an individual paper.
export const iCore = Object.fromEntries(venues.map(([name,rank,id]) => [name,{
  rank, system:'ICORE 2026', url: 'https://portal.core.edu.au/conf-ranks/'+id+(typeof id==='number'?'/':''),
}]));

// Use the journal's publication year, not a conference ranking edition.
const journals = {
  'Mathematics and Computers in Simulation': {
    2025: {
      rank:'Q1', system:'SCImago SJR 2025',
      url:'https://www.scimagojr.com/journalsearch.php?clean=0&q=12166&tip=sid',
    },
  },
};
export function rankingFor({venue,year,track}) {
  if (track === 'journal article') return journals[venue]?.[year];
  if (track === 'research paper') return iCore[venue];
}
