"use strict";
const profiles = {
  matta: ['Gordon Matta-Clark','ARTIST / PHOTOGRAPHER','A New York artist best known for making radical cuts into buildings. In 1972 and 1973 he also photographed writing across the city. Those images became both a record of the early scene and the material for his own Graffiti Photoglyphs.','https://whitecolumns.org/exhibitions/gordon-matta-clark-nyc-graffiti-archive-1972-3/'],
  phase: ['PHASE 2','WRITER','A pioneering Bronx writer associated with the rounded lettering often called bubble letters. His name appears in the 1972–73 photographic archive, a record of the period when subway writing was developing its own visual language.','https://whitecolumns.org/exhibitions/gordon-matta-clark-nyc-graffiti-archive-1972-3/'],
  stay: ['STAY HIGH 149','WRITER','Wayne Roberts was an early New York subway writer whose tag often included a haloed stick figure. His work ranged from that instantly recognizable signature to large pieces on IRT subway cars.','https://www.at149st.com/stayhigh.html'],
  lee163: ['LEE 163rd','WRITER','An early New York writer documented in the 1972–73 archive. The @149st collection preserves an example of his tag. His name is a separate entry from the later whole-car writer in the film section.','https://www.at149st.com/tags.html'],
  dondi: ['DONDI','WRITER','Donald Joseph White, known as DONDI, was a New York subway writer celebrated for the scale and clarity of his lettering. The Children of the Grave cars belong to the body of work that made him a central figure in subway writing.','https://www.nga.gov/artworks/173385-dondi'],
  cooper: ['Martha Cooper','PHOTOGRAPHER','Cooper photographed New York subway writing at a time when the pieces could disappear quickly. Her images document both finished work and the people who made it. She co-authored Subway Art, published in 1984.','https://www.stevenkasher.com/exhibitions/martha-cooper/featured-work?view=thumbnails'],
  chalfant: ['Henry Chalfant','PHOTOGRAPHER / FILMMAKER','Chalfant photographed subway cars from the side so the lettering could be read across the full car. His archive is the subject of the Bronx Museum exhibition Art vs. Transit, 1977–1987. He co-authored Subway Art.','https://bronxmuseum.org/exhibition/henry-chalfant-art-vs-transit-1977-1987/'],
  ahearn: ['Charlie Ahearn','FILMMAKER','An independent filmmaker who directed Wild Style. He built a fictional story around New York’s early hip-hop scene, casting people from that scene instead of treating writing, rap and breaking as separate worlds.','https://www.moma.org/calendar/events/3762'],
  lee: ['Lee Quiñones','WRITER / PAINTER','A New York subway writer known for painting on the scale of whole cars. He played Zoro, the writer at the center of Wild Style, and later exhibited paintings in New York and Europe.','https://www.leequinones.com/bio'],
  pink: ['Lady Pink','WRITER / PAINTER','Born Sandra Fabara in Ecuador and raised in New York, she began writing as a teenager and became one of its best-known women practitioners. She plays Rose in Wild Style and went on to make murals and paintings.','https://nmaahc.si.edu/latinx/lady-pink'],
  fab: ['Fab 5 Freddy','ARTIST / PRODUCER','Fred Brathwaite was part of The Fabulous 5 and helped connect writing and early hip-hop with downtown New York art and music. He co-developed the idea for Wild Style, worked on its music and played Phade.','https://archives.nypl.org/scp/186081']
  ,taki: ['TAKI 183','WRITER','A Washington Heights writer whose signature drew citywide attention after a 1971 newspaper profile. His visibility helped popularize name-and-number tags; he himself points to earlier writers rather than claiming to have invented them.','https://www.taki183.net/']
  ,julio: ['JULIO 204','WRITER','An early Inwood writer whose tag paired his name with a street number. His local presence predated the wave of press attention around New York writing in 1971.','https://whitney.org/events/gordon-matta-clark']
  ,seen: ['SEEN','WRITER','Richard Mirando grew up in the Bronx and became known for painting on the scale of whole subway cars with the United Artists crew. His work is documented in the subway photography shown in Art vs. Transit at the Bronx Museum.','https://bronxmuseum.org/exhibition/henry-chalfant-art-vs-transit-1977-1987/']
  ,haring: ['Keith Haring','ARTIST','From 1980 to 1985, Haring drew in white chalk on the black paper covering unused subway advertising panels. The images were made for people on the platform to encounter, a distinct practice from lettering on the outside of trains.','https://www.moma.org/artists/2505-keith-haring']
  ,basquiat: ['Jean-Michel Basquiat','ARTIST','Born in Brooklyn, Basquiat first gained attention in the late 1970s through cryptic texts written under the shared SAMO© name. He went on to make paintings that put language alongside histories of race, power and culture.','https://whitney.org/artists/69']
  ,diaz: ['Al Díaz','WRITER / ARTIST','A first-generation New York subway writer who worked as BOMB-1 before co-creating SAMO©. He continued making text-based work, including pieces assembled from letters cut out of subway signs.','https://al-diaz.com/about/']
  ,ramm: ['RAMMELLZEE','WRITER / ARTIST / MC','A New York writer who developed Gothic Futurism, a theory and a visual language that imagined letters breaking free from rules imposed on them. He took the idea from lettering into records, sculpture, costumes and performance.','https://www.museion.it/press/rmmllzee_small_single_3.pdf']
  ,krob: ['K-Rob','MC','A New York MC heard on the 1983 single Beat Bop. The record pairs his performance with a second voice and an extended, spacious production; it survives as a document of early recorded hip-hop.','https://www.moma.org/artists/69816-k-rob']
  ,wong: ['Martin Wong','ARTIST / COLLECTOR','A painter and a longtime supporter of New York’s writing scene. He collected pieces and blackbooks at a time when much of the work was ephemeral, then donated the collection to the Museum of the City of New York in 1994.','https://www.moma.org/artists/7094-martin-wong']
  ,tats: ['TATS CRU','CREW','A Bronx crew whose members moved from painting trains to making public and commissioned murals. Their lettering and portraits brought the visual language of subway writing onto neighborhood walls.','https://mediaguide.urban-nation.com/artist/tats-cru']
  ,crash: ['CRASH','WRITER / ARTIST','John Matos is a Bronx writer who took his use of scale and lettering from subway cars to canvas and public murals. His own archive lists installations at both the Bronx Museum and the Graffiti Hall of Fame in 1999.','https://www.crashone.com/major-works']
  ,daze: ['DAZE','WRITER / ARTIST','Chris Ellis began painting New York subway cars in 1976. He later took the city itself into his studio work, often depicting the platforms, neighborhoods and trains that shaped his practice.','https://www.mcny.org/event/daze-and-ahearn-martin-wongs-legacy-and-80s-downtown-art-scene']
  ,futura: ['FUTURA 2000','WRITER / ARTIST','Leonard Hilton McGurr began writing in New York in the early 1970s. Abstraction became central to his work: washes of color and thin, sweeping marks showed how far painting on steel could depart from conventional name lettering.','https://www.mcny.org/sites/default/files/2016-11/City%20as%20Canvas%20Pre%20and%20Post%20Artist%20Spotlights.pdf']
  ,blade: ['BLADE','WRITER','A Bronx writer whose large-scale subway paintings are preserved in photographs. The Bronx Museum featured those records in its survey of the subway scene, Art vs. Transit.','https://bronxmuseum.org/exhibition/henry-chalfant-art-vs-transit-1977-1987/']
  ,zephyr: ['ZEPHYR','WRITER','A New York subway writer whose work appears in major photographic and museum archives of the era. He was also one of the writers who made the Wild Style mural.','https://artinthestreets.org/media/8a6cb886c0786c12ffc8ef797b8ede78']

  ,aone: ["A-One", "WRITER / ARTIST", "Anthony Clark was part of the Tag Master Killers circle. He showed at Fashion Moda in 1982, placing lettering and imagery from New York writing into an installation made for the gallery.", "https://www.mfa.org/exhibition/writing-the-future/basquiat-contemporaries-exhibition-timeline"]
  ,koor: ["Kool Koor", "WRITER / ARTIST", "A South Bronx writer and painter whose work moved between subway writing and galleries. His futuristic paintings were shown at Fashion Moda in the 1982 exhibition Camouflaged Panzerism.", "https://www.mfa.org/exhibition/writing-the-future/basquiat-contemporaries-exhibition-timeline"]
  ,toxic: ["TOXIC", "WRITER / ARTIST", "A Bronx writer and painter who was part of the Tag Master Killers circle. He exhibited at Fashion Moda in 1982 in a show that made the gallery itself part of the work.", "https://www.mfa.org/exhibition/writing-the-future/basquiat-contemporaries-exhibition-timeline"]
  ,skeme: ["SKEME", "WRITER", "A Bronx subway writer from the early 1980s whose work was photographed and preserved in the archive shown at the Bronx Museum.", "https://bronxmuseum.org/exhibition/henry-chalfant-art-vs-transit-1977-1987/"]
};
const entries = {
  tags: {"year": 1971, "short": "Names on the city", "kind": "EARLY WRITING", "date": "1971", "title": "Names on the City", "place": "Upper Manhattan · Washington Heights and Inwood", "body": "The 1971 newspaper profile of [[taki]] gave name writing a citywide audience. That attention was not the beginning: [[julio]] was already writing in Inwood. The numbers attached a name to a street and gave a short signature a local identity.", "car": "NYC • 1971", "links": [["Read the Whitney’s account", "https://whitney.org/events/gordon-matta-clark"], ["Visit the writer’s archive", "https://www.taki183.net/"]]},
  early: {
    year: 1972, short: 'The early record', kind: 'ARCHIVE RECORD', date: '1972–73',
    title: 'The Early Record', place: 'New York City · Photographic archive',
    body: '[[matta]] photographed writing on walls, trucks and trains across New York. His archive preserves names including [[phase]], [[stay]] and [[lee163]]. This entry is citywide: the archive is not a map of where those writers lived.',
    car: 'NYC • EARLY RECORD',
    links: [['View the 1972–73 archive', 'https://whitecolumns.org/exhibitions/gordon-matta-clark-nyc-graffiti-archive-1972-3/']]
  },
  bench: {
    year: 1977, short: 'Writers’ Bench', kind: 'MEETING PLACE', date: '1970s–LATE 1980s',
    title: 'The Writers’ Bench', place: '149th Street–Grand Concourse · Bronx',
    body: 'Writers from across the city met on the uptown platform where the 2 and 5 came together. They traded sketches in blackbooks and watched new pieces go by. That practice, known as benching, turned a subway platform into a place to share and critique work. The wider Bronx scene included writers such as [[blade]], [[daze]] and [[skeme]].',
    car: 'IRT • 149 ST',
    links: [['Read the @149st account', 'https://at149st.com/bench.html'], ['Explore the Bronx Museum archive', 'https://bronxmuseum.org/exhibition/henry-chalfant-art-vs-transit-1977-1987/']]
  },
  samo: {"year": 1978, "short": "SAMO©", "kind": "STREET WRITING", "date": "LATE 1970s", "title": "SAMO©", "place": "Lower Manhattan · Neighborhood context", "body": "[[basquiat]] and [[diaz]] wrote short, cryptic texts on Lower Manhattan walls under a shared name, SAMO©. The texts were a different use of writing in public from the name-based lettering traveling on subway cars.", "car": "NYC • 1978", "links": [["Read the Smithsonian profile", "https://nmaahc.si.edu/latinx/jean-michel-basquiat"], ["Read the co-creator’s account", "https://al-diaz.com/press-kit/"]]},
  dondi: {
    year: 1980, short: 'Whole-car piece', kind: 'DOCUMENTED WORK', date: '1980',
    title: 'Children of the Grave, Part 3', place: '[[dondi]] · New Lots area, Brooklyn',
    body: '[[dondi]] worked across the full height and length of a subway car. [[cooper]] photographed him making it at New Lots in Brooklyn. The pin marks the New Lots area, not the exact location of the car.',
    car: 'NEW LOTS • 1980',
    links: [['See the original photograph', 'https://www.newyorker.com/galleries/gallery-seeing-the-subway'], ['Read the gallery’s documentation', 'https://www.stevenkasher.com/exhibitions/martha-cooper/featured-work?view=thumbnails']]
  },
  mad: {"year": 1980, "short": "Mad Seen", "kind": "DOCUMENTED WORK", "date": "1980", "title": "Mad Seen", "place": "New York City subway · Photograph", "body": "[[seen]] took writing to the scale of an entire subway car. In a photograph catalogued as Mad Seen, [[chalfant]] preserved one example from 1980. It is shown here as an archival record, not as evidence of which line carried the car.", "car": "NYC • 1980", "links": [["See the photograph at the National Gallery of Art", "https://www.nga.gov/artworks/173342-mad-seen"], ["Explore the Bronx Museum archive", "https://bronxmuseum.org/exhibition/henry-chalfant-art-vs-transit-1977-1987/"]]},
  wave: {"year": 1981, "short": "New York/New Wave", "kind": "EXHIBITION", "date": "1981", "title": "New York/New Wave", "place": "P.S.1 · Long Island City, Queens", "body": "The P.S.1 exhibition brought together pictures, poetry, music and writing from overlapping New York scenes. [[basquiat]], [[haring]], [[crash]], [[futura]], [[dondi]] and [[lee]] appear in the exhibition record. They shared a room, not a single style.", "car": "NYC • 1981", "links": [["Explore the exhibition timeline", "https://www.mfa.org/exhibition/writing-the-future/basquiat-contemporaries-exhibition-timeline"]]},
  fashion: {"year": 1982, "short": "Fashion Moda", "kind": "ARTIST-RUN SPACE", "date": "1980–82", "title": "Fashion Moda", "place": "South Bronx · Artist-run space", "body": "In 1980, [[crash]] organized an exhibition at Fashion Moda that included [[daze]], [[futura]] and [[pink]]. Two years later, [[aone]], [[koor]] and [[toxic]] built a futuristic setting for their paintings there. The South Bronx had its own spaces for this work, not just ties to downtown galleries.", "car": "NYC • FASHION MODA", "links": [["Read the exhibition history", "https://www.mfa.org/exhibition/writing-the-future/basquiat-contemporaries-exhibition-timeline"]]},
  wild: {
    year: 1983, short: 'Wild Style', kind: 'FILM', date: '1983 · U.S. RELEASE',
    title: 'Wild Style', place: 'South Bronx · Directed by [[ahearn]]',
    body: 'Set against the early-1980s South Bronx, Wild Style follows a writer named Zoro, played by [[lee]]. [[pink]] plays Rose, and [[fab]] plays Phade. The story is fictional, but the writers, DJs, MCs and breakers on screen came from the culture the film depicts. [[zephyr]] helped paint the Wild Style mural.',
    car: 'NYC • WILD STYLE',
    links: [['Explore the film at MoMA', 'https://www.moma.org/calendar/events/3762'], ['Read the AFI record', 'https://catalog.afi.com/Film/58164-WILD-STYLE']]
  },
  beat: {"year": 1983, "short": "Beat Bop", "kind": "RECORDING", "date": "1983", "title": "Beat Bop", "place": "New York City · Vinyl single", "body": "[[ramm]] and [[krob]] recorded Beat Bop, produced by [[basquiat]], who also made its sleeve art. The record is a tangible meeting point between the city’s writing, painting and recorded hip-hop.", "car": "NYC • 1983", "links": [["View the record at MoMA", "https://www.moma.org/collection/works/177362"], ["Read the Saint Louis Art Museum’s account", "https://www.slam.org/read-watch-listen/beat-bop/"]]},
  book: {
    year: 1984, short: 'Subway Art', kind: 'PUBLICATION', date: '1984',
    title: 'Subway Art', place: '[[cooper]] & [[chalfant]] · Photobook',
    body: 'The photographers’ book took subway writing beyond the New York platforms where people had watched it pass. Side-on photographs let readers study entire cars: the letterforms, the scale and the way a piece worked across windows and doors.',
    car: 'NYC • SUBWAY ART',
    links: [['See the publisher’s edition', 'https://www.thamesandhudson.com/products/subway-art'], ['Explore Art vs. Transit', 'https://bronxmuseum.org/exhibition/henry-chalfant-art-vs-transit-1977-1987/']]
  },
  crack: {"year": 1986, "short": "Crack Is Wack", "kind": "PUBLIC MURAL", "date": "1986", "title": "Crack Is Wack", "place": "East 128th Street and Second Avenue · East Harlem", "body": "After making chalk drawings on subway platforms, [[haring]] painted this two-sided handball-court mural in response to the crack epidemic. It is public wall painting, not a subway piece, and the court is still a landmark.", "car": "NYC • 1986", "links": [["Visit the NYC Parks landmark", "https://nycgovparks.org/parks/crack-is-wack-playground"], ["Read the artist foundation’s record", "https://www.haring.com/%21/art-work/108-2"]]},
  clean: {"year": 1989, "short": "Clean Car era", "kind": "TURNING POINT", "date": "MAY 1989", "title": "The Clean Car Era", "place": "New York City subway · Systemwide", "body": "The Transit Authority removed the last graffiti-covered car still in service under its Clean Car Program in May 1989. That changed how long a painted car could circulate. It did not end writing in New York: walls and other surfaces remained part of the culture.", "car": "NYC • 1989", "links": [["Explore the Transit Museum’s account", "https://www.nytransitmuseum.org/meet-the-birds/"], ["Read the program record", "https://www.ojp.gov/pdffiles1/Digitization/122002NCJRS.pdf#page=6"]]},
  wong: {"year": 1994, "short": "The Wong collection", "kind": "ARCHIVE", "date": "1994", "title": "From Blackbook to Archive", "place": "Museum of the City of New York · East Harlem", "body": "[[wong]] donated a collection of canvases, blackbooks and other records that kept many New York writers’ work accessible after the subway era. It preserves work by artists including [[daze]], [[futura]], [[pink]] and [[lee]].", "car": "NYC • 1994", "links": [["Read the museum’s collection history", "https://blog.mcny.org/2014/12/23/martin-wongs-papers-a-deeper-look-at-the-graffiti-art-collector/"], ["Explore City as Canvas", "https://www.mcny.org/exhibition/cityascanvas"]]},
  walls: {"year": 1997, "short": "Bronx walls", "kind": "PHOTO ARCHIVE", "date": "NOVEMBER 1997", "title": "The Walls Kept Talking", "place": "Bronx · Walls documented in the photo archive", "body": "Photographs published by Art Crimes show work at a Bronx Hall of Fame in November 1997. [[tats]] helped make that record possible. This is a Bronx archive entry, separate from the Graffiti Hall of Fame at 106th and Park in East Harlem.", "car": "NYC • 1997", "links": [["See the 1997 photo archive", "https://www.graffiti.org/nyc/newyork_35.html"], ["Read about the crew", "https://mediaguide.urban-nation.com/artist/tats-cru"]]},
  hall: {"year": 1999, "short": "From steel to walls", "kind": "MURAL INSTALLATIONS", "date": "1999", "title": "From Steel to Walls", "place": "Bronx Museum and Graffiti Hall of Fame · Bronx and East Harlem", "body": "[[crash]] lists mural installations at the Bronx Museum and at East Harlem’s Graffiti Hall of Fame in 1999. His trajectory from subway writing to two different public-facing spaces closes this chapter without closing the story of New York writing.", "car": "NYC • 1999", "links": [["Read the artist’s record", "https://www.crashone.com/major-works"], ["Explore the Hall of Fame’s history", "https://www.graffitihalloffame.com/pages/history-of-graffiti-hall-of-fame"]]},
};
const el = (id) => document.getElementById(id);
const buttons = {};
const pins = [...document.querySelectorAll(".pin")];
const coords = {bench:[461,173.4],dondi:[508.4,396.8],crack:[455.4,205.4],hall:[442.1,227.5]};
const mapSvg = el("city");
const profile = el('profile');
const placePins = () => {
  const box = mapSvg.getBoundingClientRect();
  const vb=mapSvg.viewBox.baseVal;
  const scale = Math.min(box.width/vb.width,box.height/vb.height);
  for(const pin of pins){
    const [x,y] = coords[pin.dataset.entry];
    pin.style.left = `${(box.width-vb.width*scale)/2+(x-vb.x)*scale}px`;
    pin.style.top = `${(box.height-vb.height*scale)/2+(y-vb.y)*scale}px`;
  }
};
function openProfile(key) {
  const [name,role,bio,source]=profiles[key];
  el('profileName').textContent=name;
  el('profileRole').textContent=role;
  el('profileBio').textContent=bio;
  el('profileSource').href=source;
  profile.showModal();
}
function richText(node,value) {
  const chunks = value.split(/(\[\[[^\]]+\]\])/);
  node.replaceChildren(...chunks.filter(Boolean).map(t=>{
    if(!t.startsWith('[['))return document.createTextNode(t);
    const [key,label]=t.slice(2,-2).split('|');
    const b=document.createElement('button');
    b.type='button'; b.className='person'; b.textContent=label||profiles[key][0];
    b.setAttribute('aria-haspopup','dialog');
    b.setAttribute('aria-label','Who is '+profiles[key][0]+'?');
    b.addEventListener('click',()=>openProfile(key));
    return b;
  }));
}
const car = document.querySelector('.car');
const replay = () => { car.classList.remove('pass'); void car.getBoundingClientRect(); car.classList.add('pass'); };
function show(key, animate = true) {
  const data = entries[key];
  if (!data) return;
  for (const [k,b] of Object.entries(buttons)) b.setAttribute('aria-pressed',String(k === key));
  for (const pin of pins) {
    const k = pin.dataset.entry;
    pin.setAttribute('aria-current',String(k === key));
    const firstYear={dondi:1980,crack:1986,hall:1999}[k];
    if(firstYear) pin.hidden = data.year < firstYear;
  }
  for(const [id,value] of Object.entries({mapyear:data.year,kind:data.kind,entrydate:data.date,entrytitle:data.title,carlabel:data.car})) el(id).textContent=value;
  richText(el('entryplace'),data.place);
  richText(el('entrybody'),data.body);
  el('links').replaceChildren(...data.links.map(([text,url])=> {
    const a=document.createElement('a');a.textContent=text;a.href=url;a.target='_blank';a.rel='noopener noreferrer';return a;
  }));
  if(animate) replay();
}
for(const [key,data] of Object.entries(entries)){
  const b=document.createElement('button');b.type='button';
  const date=document.createElement('strong');date.textContent=data.year;
  const name=document.createElement('span');name.textContent=data.short.replace(/\[\[([a-z0-9]+)(?:\|([^\]]+))?\]\]/g,(_,id,label)=>label||profiles[id][0]);
  b.append(date,name);b.addEventListener('click',()=>show(key));el('years').append(b);buttons[key]=b;
}
el('years').addEventListener('keydown',e=>{
  if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home','End'].includes(e.key)) return;
  const keys=Object.keys(buttons);const from=Object.values(buttons).indexOf(document.activeElement);
  if(from<0) return;
  e.preventDefault();
  const next=e.key==='Home'?0:e.key==='End'?keys.length-1:(from+(['ArrowLeft','ArrowUp'].includes(e.key)?-1:1)+keys.length)%keys.length;
  buttons[keys[next]].focus();show(keys[next]);
});
const people = el('peopleList');
for(const [key,data] of Object.entries(profiles).sort((a,b)=>a[1][0].localeCompare(b[1][0], 'en'))){
  const b=document.createElement('button');b.type='button';b.className='person';
  b.textContent=data[0];b.setAttribute('aria-haspopup','dialog');b.addEventListener('click',()=>openProfile(key));
  people.append(b);
}
for(const pin of pins)pin.addEventListener('click',()=>{
  show(pin.dataset.entry);
  if(matchMedia('(max-width:660px)').matches) document.querySelector('.detail').scrollIntoView({block:'start'});
});
el('replay').addEventListener('click',replay);
new ResizeObserver(placePins).observe(mapSvg);placePins();show('bench',false);

const pause = el('pauseTrains');
const motion = matchMedia('(prefers-reduced-motion: reduce)');
pause.addEventListener('click',()=>{
  const playing=!mapSvg.animationsPaused();
  if(playing) mapSvg.pauseAnimations(); else mapSvg.unpauseAnimations();
  pause.textContent=playing?'Play trains':'Pause trains';
});
const syncMotion=()=>{
  pause.hidden=motion.matches;
  if(motion.matches) mapSvg.pauseAnimations(); else mapSvg.unpauseAnimations();
  pause.textContent='Pause trains';
};
motion.addEventListener('change',syncMotion); syncMotion();
