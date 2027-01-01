# Series bible

## CURRENT SERIES (from 2026-12-30): "Table Four" — 3D (Blender) animated drama, viewers vote
Same channel, look, pipeline, format and guardrails as Group Project / Answer Key below. Slugs `tf01-...`, `tf02-a-...`. Arc id
`s5-table-four` in log.json. Same rules: standalone "What would YOU do?" dilemma (A/B), stake spoken by the hero by ~3 s, a big readable
prop in the hero's hands in frame 1 (daylight, hero alone walking at the lens), a spoken line in every shot, no relief beat before 8 s, a
rewatch clue on screen early and named in the pinned comment, Instagram caption opens on the mystery + clue. Wrap up within ~5 episodes.
**Premise:** Priya, a waitress at Rosa's Diner (and a Halden first-year), carries two milkshakes to table four (the window booth) and
freezes: Marco, her best friend Jess's boyfriend, is holding hands with another girl (Jade). Marco: 'Jess can't find out. Not till
Friday.' Jess calls Priya on speaker ('Marco says he's studying tonight. Seen him?'), Marco sees Priya, comes over and begs ('Please.
Don't tell Jess. Give me one day.'), Jess: 'Priya? Just tell me. Is he lying to me?' **Clue:** a little white gift bag on table four with a
red ring box and a tag 'FOR J' + heart (Jess? or Jade?). Vote A TELL HER / B KEEP QUIET (tie-break A).
**Story plan (votes bend it):** the truth is ambiguous on purpose: Jade could be the other girl, or Marco's cousin helping him choose a
ring for Jess (Friday = Jess's birthday). Tell her -> Jess storms into the diner, Marco's surprise (or his lie) blows up, and someone
blames Priya / Keep quiet -> Friday comes, and Jess finds out Priya knew. Consequences stack: the friendship, Priya's job at Rosa's
(Rosa returns from Last $100), who Jade really is, whether Marco deserves a second chance. Lying never pays off without consequences;
staying quiet is never boring.
**Cast (original characters):**
- **Priya** (19, waitress at Rosa's): warm brown skin, long black hair down her back with a side-swept fringe, small gold studs, mint-green
  top, white waist apron, red name tag, black trousers, white sneakers. Torn, loyal. Voice `af_jessica` (caption fill `#9ff0c8`).
  `Char('priya', skin=(0.45, 0.27, 0.17), hair='short', hair_col=(0.02, 0.016, 0.014), top=(0.3, 0.72, 0.6), top_kind='sweater', pants=(0.04, 0.04, 0.05), shoes=(0.93, 0.93, 0.9), height=0.96, width=0.9, seed=81)` + long hair/side locks/fringe/studs/apron/tag (tf01 scene3d.py; hair sheen 0.08).
- **Marco** (Jess's boyfriend): tan skin, black combed-up hair, black jacket over a white tee, light-blue jeans, white sneakers. Charming,
  cornered. Voice `am_onyx` (caption fill `#c9f2a8`). `Char('marco', skin='tan', hair='short', hair_col=(0.03, 0.025, 0.02), top=(0.05, 0.05, 0.06), top_kind='jacket', pants=(0.33, 0.43, 0.6), shoes=(0.93, 0.93, 0.9), height=1.04, width=1.0, seed=82)` + quiff + tee.
- **Jade** (the girl at table four, identity open): light skin, dark-brown curls, gold hoops, red jacket, black jeans, white sneakers.
  Voice `af_river` (caption fill `#ffc0a8`). `Char('jade', skin='light', hair='curly', hair_col=(0.06, 0.04, 0.03), top=(0.75, 0.12, 0.14), top_kind='jacket', pants=(0.03, 0.03, 0.04), shoes=(0.92, 0.92, 0.9), height=0.95, width=0.9, seed=83)` + hoops.
- **Jess** (Priya's best friend, on screen from tf02): deep-brown skin, black hair in a high ponytail with a yellow scrunchie, small silver
  studs, pink hoodie, light-grey joggers, white sneakers. Fierce, proud. Voice `af_aoede` (caption fill `#ffb8d8`).
  `Char('jess', skin=(0.24, 0.13, 0.075), hair='short', hair_col=(0.025, 0.018, 0.014), top=(0.95, 0.45, 0.66), top_kind='hoodie', pants=(0.72, 0.72, 0.74), shoes=(0.93, 0.93, 0.9), height=0.97, width=0.9, seed=84)` + ponytail/scrunchie/studs (tf02 scene3d.py).
- **Rosa** (owner, from Last $100) in the background behind the counter; Narrator `am_michael`.
**Places/props (tf01 scene3d.py/textures.py):** Rosa's Diner by day (lh07's set, x = 300) with table four = the window booth (BX = RX-2.25,
BY = 0.4; a '4' stand on the table; bench backs lowered to 0.55 m so seated heads clear them), a two-top by the aisle (RX-0.05, -0.5), the
tray with two pink milkshakes, Priya's phone (JESS · ON SPEAKER), the gift bag (BAG, ring box, tag FOR J). Staff board now has PRIYA.
**Staging that works:** hand-holding across the booth: sit them 0.64 m from the table centre, chest 0.25, reaching arm (-1.5, ±0.05, 0) with
elbow -0.05 (hands meet at z 0.83); a phone held for speaker: `arm_r=(-0.8, 0, -0.4)`, elbow -1.45, phone 5 cm above the hand (negative z on
the right shoulder brings the hand in, positive pushes it out); the reveal of the booth from beside Priya (camera = her head - 0.3 m along
her facing + 0.5 m to her right, 24 mm) fits both people, the joined hands, the bag and the tray in the foreground. Over-the-shoulder
cameras behind a standing hero hide a seated person in the far booth: check with a projection (world_to_camera_view) before rendering.
- **Data 2026-12-30 (gp05 ending, ~24 h):** no numbers for the 6th day: Windsor.ai still pauses every read (Free plan, 3 accounts
  connected). Buffer still blocks YouTube/TikTok uploads (23rd day). Part-N episodes sat at 121-137 Instagram views and endings alone
  don't travel (fk06 133 vs lh07 805), so tf01 is a new, everyday dilemma in a bright location not seen for 19 days.
- **tf01 (NEW STORY, Ep 1):** hook "HE'S TAKEN. / SO WHO'S SHE?" Priya walks at the lens with the milkshake tray; booth reveal ('That's
  Marco. My best friend's boyfriend.'); Marco to Jade over the joined hands ('Jess can't find out. Not till Friday.'); Jess on speaker;
  Marco sees Priya, Jade turns ('Marco? Why is she staring at us?'); Marco begs (8.2 s); Jess: 'Is he lying to me?'; Priya into the lens.
  Vote A TELL HER / B KEEP QUIET. Posted 2026-12-30 (Instagram media 17928008331532033; YouTube PENDING, TikTok MANUAL).
- **Data 2026-12-31 (tf01, ~24 h):** no numbers for the 7th day: Windsor.ai still pauses every read (Free plan, 3 accounts connected), so
  no comments and tf01's vote went to the tie-break (A). Buffer still blocks YouTube/TikTok uploads (24th day).
- **tf02 (A: TELL HER, tf01 tied 0-0, tie-break A):** hook 'SHE TOLD HER. / JESS IS HERE.' Priya with the tray; Priya on the phone facing
  the door ('Jess, I'm so sorry. He's at table four.'); NEW Jess storms in through the front door at the lens ('Where is he? Priya, where
  is he?'); NEW wide from the near bench: Jess at the aisle end of table four points at Marco ('Studying, Marco? Really?'); over Jess's
  shoulder, Marco on his feet, hands out ('Jess, wait! It's not what you think!'); NEW Jade holds up the open ring box ('I'm his cousin! The
  ring's for you, Jess!'); over Priya's shoulder, Jess points at her ('You nearly ruined it. Say sorry. Now.'); Priya into the lens.
  **Clue:** Jade's phone face up on table four: 'M' + heart, 5:14 PM (two minutes after Priya's 5:12 call): 'JUST SAY YOU'RE MY COUSIN.'
  Vote A SAY SORRY / B SHOW THE TEXT (tie-break A). Plan: A -> Priya apologises, Jess says yes to the ring, but the text is still there
  (Friday party); B -> Priya shows Jess the phone, Jade and Marco have to explain who 'M' is (Jade's other boyfriend Matt? or Marco?).
  Staging: a wide of the booth from behind the near bench (camera BX+0.6, BY-1.35, z 1.45, 17 mm) keeps Marco seated, the bag and the '4'
  stand and Jess standing at the aisle end in one frame (a camera on the booth's axis hides Marco behind Jade); facing the bright door the
  key light washes faces out: drop `r_door` to 12 and the sun to 45 for that shot.
  Posted 2026-12-31 (Instagram media 18112835215970957; YouTube PENDING, TikTok MANUAL).
- **Data 2027-01-01 (tf02, ~22 h):** no numbers for the 8th day: Windsor.ai still pauses every read (Free plan, 3 accounts connected), so
  no comments and tf02's vote went to the tie-break (A). Buffer still blocks YouTube/TikTok uploads (25th day).
- **tf03 (A: SAY SORRY, tf02 tied 0-0, tie-break A):** hook 'SHE SAID SORRY. / THEN IT BUZZED.' Priya with the tray; NEW over Jess's
  shoulder on Priya ('Jess, I'm sorry. I got it all wrong.'); over Jess's shoulder, Marco holds out the open ring box in both hands ('It's for
  Friday. Your birthday, Jess.'); NEW low front angle on Jess pointing at Priya ('Sorry's not enough. Don't come Friday.'); over Priya's
  shoulder, Marco (ring box in BOTH hands, Jess beside him) smirks ('No hard feelings, Priya.') and at 7.7 s Jade's phone on the table lights
  up (buzz); NEW top-down push-in on the phone: 'M' + heart, 5:31 PM: 'SHE SAID SORRY? LOL. FRIDAY. JUST US.'; NEW over Priya's shoulder on
  Jade ('Don't. You already said sorry once.'); Priya into the lens. **Clue:** Marco's hands were full when M texted (so M may not be Marco).
  Vote A SHOW JESS / B ASK JADE (tie-break A). Plan: tf04 = FINALE VOTE. A -> Priya shows Jess the text, Jade/Marco must explain who M is;
  B -> Priya takes Jade aside: M is someone else (Jade's secret, or Marco's second phone). Staging: Jade's phone moved to the table's aisle
  end (BX+0.1, BY-0.05) so a shot over Priya's shoulder (20 mm, target 0.6 Marco's head + 0.4 phone) holds Marco's face, the ring box in his
  hands and the phone in one frame; Jess steps next to Marco (BX+1.2, BY+0.62) after the ban so she doesn't block it. Ring box held out in
  both hands: arm (-1.05, 0, +-0.3), elbow -0.55 (hands 0.5 m in front at chest height).
  Posted 2027-01-01 (Instagram media 18107247509674965; YouTube PENDING, TikTok MANUAL).
---
## ARCHIVE (2026-12-25 .. 2026-12-29): "Group Project" — 3D (Blender) animated drama, viewers vote
Same channel, look, pipeline, format and guardrails as Answer Key / Finders Keepers / Last $100 below. Slugs `gp01-...`, `gp02-a-...`. Arc id
`s4-group-project` in log.json. Same Answer Key rules: standalone "What would YOU do?" dilemma (A/B), stake spoken by the hero by ~3 s,
a big readable prop in the hero's hands in frame 1 (daylight, hero alone walking at the lens), a spoken line in every shot, no relief
beat before 8 s, a rewatch clue on screen early and named in the pinned comment, Instagram caption opens on the mystery + clue. Wrap up
within ~5 episodes (finale vote, then the ending).
**Premise:** Dev, a first-year at the fictional Halden College, built Group 4's SOLAR WATER FILTER project alone; on final-project day in
Lecture Hall 2 the best project wins the summer internship. His team leader Kyle takes the board out of his hands, tells Prof. Marsh he
designed every part himself, and gets the internship; then threatens Dev ('Say one word, I'll say you did nothing.'). Marsh: 'Anyone else
from Group 4?' **Clue:** Kyle's cue card on his table, in his own handwriting: 'HOW DOES IT WORK??' / '-> ASK DEV' (Kyle can't explain it).
Vote A EXPOSE HIM / B LET IT GO (tie-break A).
**Story plan (votes bend it):** expose him -> Dev speaks up, Kyle calls him a liar, Marsh tests them both with one question about the
filter (the card pays off), but the rest of Group 4 backs Kyle / let it go -> Kyle starts his internship, then the filter breaks at the
demo and Kyle blames Dev in front of everyone. Consequences stack: the internship, the grade for the whole group, why Kyle needs it so
badly (a sympathetic secret for the 'bad' side), and whether Dev turns into Kyle. Stealing credit never pays off without consequences;
staying quiet is never boring.
**Cast (original characters):**
- **Dev** (19, engineering first-year): brown skin, short black hair, round black glasses, bright orange hoodie, dark-blue jeans, white
  sneakers. Quiet, proud of his work. Voice `am_echo` (caption fill `#ffcf9e`).
  `Char('dev', skin=(0.42, 0.25, 0.15), hair='short', hair_col=(0.02, 0.015, 0.012), top=(0.9, 0.28, 0.02), top_kind='hoodie', pants=(0.1, 0.14, 0.26), shoes=(0.93, 0.93, 0.9), height=0.98, width=0.93, seed=71)` + glasses (gp01 scene3d.py; hair sheen 0.08).
- **Kyle** (Group 4's team leader): light skin, brown combed-up hair, royal-blue jacket over a white shirt, black trousers, white sneakers,
  confident smirk. Voice `am_fenrir` (caption fill `#a9c8ff`). `Char('kyle', skin='light', hair='short', hair_col=(0.28, 0.17, 0.08), top=(0.08, 0.17, 0.55), top_kind='jacket', pants=(0.05, 0.05, 0.06), shoes=(0.93, 0.93, 0.9), height=1.05, width=1.02, seed=72)` + quiff + shirt.
- **Prof. Marsh** returns (Answer Key's professor; here he runs Engineering 101 final projects). Look/voice as below (ak02 code, copied into gp01).
- Narrator `am_michael`, third person, short lines.
**Places/props (gp01 scene3d.py/textures.py):** Lecture Hall 2 (x = 460) with the screen FINAL PROJECTS · BEST PROJECT WINS THE SUMMER
INTERNSHIP · ENGINEERING 101 · PROF. MARSH, an easel at the front (E = RX+1.2, 3.55), six student extras in the rows; Dev's foam project
board (SOLAR WATER FILTER, filter drawing, GROUP 4 tag, 0.6 x 0.45 m); Kyle's cue card (clue). Dev sits front row by the aisle (RX-1.0),
Kyle beside him (RX-1.72). **Staging that works:** the board held at the waist (`arm` -0.45, elbow -0.7, board 4 cm below the hands'
midpoint) keeps the face clear in the hook; a handshake between two people facing ±X uses the hands on the camera side (Kyle `l`, Marsh
`r`, arm -0.6, elbow -0.3, 0.83 m apart) shot from the audience side at 24 mm from ~1.9 m; Kyle's beige jacket read as skin, so royal blue.
- **Data 2026-12-25 (ak05 ending, ~24 h):** no numbers: Windsor.ai paused every read (Free plan includes 1 account; 3 are connected:
  instagram, tiktok_organic, youtube). Buffer still blocks YouTube/TikTok uploads (18th day). gp01 keeps the Answer Key rules above.
- **gp01 (NEW STORY, Ep 1):** hook 'HE BUILT IT. / KYLE TOOK IT.' Dev walks up the aisle with the board; 'Best project gets the internship.
  I built it.'; Kyle takes the board ('Relax. I'm the leader. I'll present it.'); at the easel with his cue card ('I designed every part.
  Myself.'); Marsh shakes his hand ('Brilliant, Kyle. Internship's yours.'); front row, Kyle leans in ('Say one word, I'll say you did
  nothing.'); Marsh: 'Anyone else from Group 4?'; Dev into the lens. Vote A EXPOSE HIM / B LET IT GO. Posted 2026-12-25 (Instagram
  media 17869706385693955; YouTube PENDING, TikTok MANUAL).
- **Data 2026-12-26 (gp01, ~23.5 h):** no numbers again: Windsor.ai still pauses every read (Free plan, 3 accounts connected), so no
  comments either and gp01's vote went to the tie-break (A). Buffer still blocks YouTube/TikTok uploads (19th day).
- **gp02 (A: EXPOSE HIM, gp01 tied 0-0, tie-break A):** NEW cast: **Maya** (Group 4): pale skin, curly auburn hair, green eyes, blue
  sweater, navy trousers, white sneakers; nervous, guilty. Voice `af_sky` (caption fill `#b6f0b0`). `Char('maya', skin='pale', hair='curly', hair_col=(0.42, 0.13, 0.05), top=(0.2, 0.3, 0.55), top_kind='sweater', pants=(0.12, 0.14, 0.2), shoes=(0.92, 0.92, 0.9), height=0.95, width=0.9, seed=73)`.
  **Ben** (Group 4): light skin, short brown hair, maroon hoodie, navy trousers; follows Kyle, silent so far. `Char('ben', skin='light', hair='short', hair_col=(0.12, 0.07, 0.04), top=(0.55, 0.2, 0.3), top_kind='hoodie', pants=(0.12, 0.14, 0.2), shoes=(0.92, 0.92, 0.9), height=1.0, width=0.98, seed=74)`.
  They sit in row 2 right behind Dev and Kyle (Maya RX-1.0, Ben RX-1.72). Hook 'HE SPOKE UP. / NOBODY BACKED HIM.' Dev, holding his board at the
  front: 'Kyle didn't build it. I did. All of it.'; Kyle stands and points: 'He's lying. He never even showed up.'; Marsh: 'Then tell me, Kyle.
  How does it work?' (the cue card pays off); Kyle: 'Ask my group. They watched me build it.'; Maya and Ben stand: 'Kyle built it. Dev did
  nothing.'; Marsh: 'Three against one. Drop it, or you fail too.' **Clue:** Kyle's yellow sticky note on Maya's red book: 'BACK ME OR WE ALL
  FAIL. - K' (why the group lies). Vote A FIGHT ON / B BACK DOWN (tie-break A). Staging: a two-shot of row 2 standing from between the rows
  (camera y ~0.4, z 1.38, 20 mm) fits both and shows their table; stepping 0.14 m forward out of the chair as `sit` goes to 0 avoids the seat.
  Posted 2026-12-26 (Instagram media 18140020852664274; YouTube PENDING, TikTok MANUAL).
- **Data 2026-12-27 (gp02, ~24 h):** no numbers for the 3rd day: Windsor.ai still pauses every read (Free plan, 3 accounts connected), so
  no comments and gp02's vote went to the tie-break (A). Buffer still blocks YouTube/TikTok uploads (20th day).
- **gp03 (A: FIGHT ON, gp02 tied 0-0, tie-break A):** same moment, Kyle/Maya/Ben still standing. Hook 'HE FOUGHT ON. / NOW THEY ALL FAIL.'
  Dev to Marsh: 'I'm not dropping it. Ask him what's inside.'; Marsh to Kyle: 'Kyle. What's inside your filter?'; Kyle stares at his table:
  'It's, uh, sand. And solar stuff.'; Dev: 'Charcoal, sand, UV lamp. I wired it.'; Marsh points at Group 4 (8.2 s): 'Group 4 lied to me. All
  three of you fail.'; Maya: 'Dev, please. If I fail, I'm out of college.' **Clue (Kyle's secret, sets up Ep 4):** Kyle's phone face up on his
  table: DEAN'S OFFICE · FINAL WARNING: ONE MORE FAIL AND YOU'RE OUT. Vote A SAVE THEM / B LET THEM FAIL (tie-break A). Ep 4 is the finale
  vote, Ep 5 the ending. Posted 2026-12-27 (Instagram media 18001534119108290; YouTube PENDING, TikTok MANUAL). Staging: `brow_tilt` is + angry/cocky, - sad/worried in practice (the lib docstring has it the other way round);
  a high shot from the front of Kyle's table (camera z 2.05, 22 mm) shows his face looking down plus the phone and cue card.
- **Data 2026-12-28 (gp03, ~22 h):** no numbers for the 4th day: Windsor.ai still pauses every read (Free plan, 3 accounts connected), so
  no comments and gp03's vote went to the tie-break (A). Buffer still blocks YouTube/TikTok uploads (21st day).
- **gp04 (A: SAVE THEM, gp03 tied 0-0, tie-break A) = FINALE VOTE:** same moment. Hook "THEY'RE SAFE. / NOW KYLE PAYS." (hook line 1 wraps past ~13 characters, line 2 past ~16, and then overlaps) Dev to
  Marsh: 'Kyle made them lie. Fail him, not them.'; Marsh points at Kyle: 'Fine. They pass. Kyle fails.'; Kyle, hands out: 'Dev, please. One
  more fail and I'm expelled.'; Marsh behind Dev: 'Your call. Save him, and share the internship.'; **Ben speaks for the first time** (voice
  `am_liam`, caption fill `#f0b8cc`), cold: 'He'd never save you. Let him fall.'; Kyle stares at his phone: 'Please. My mum can't find out.'
  **Clue (Kyle's sympathetic secret):** his phone now shows MUM: 'DID YOU GET THE INTERNSHIP? IT'S OUR LAST CHANCE TO PAY YOUR FEES. x', 2
  MISSED CALLS. Vote A SAVE KYLE / B LET HIM FALL (tie-break A), FINAL VOTE; gp05 is the ending (A: Dev says Kyle helped, they share the
  internship and Kyle has to learn the filter from Dev; B: Kyle is expelled and Dev wins alone, but sees the phone). Staging: a front
  single on Kyle from 2.0 m along his facing, 0.12 m below the head, aimed 0.36 m below it, keeps his raised hands and his table (phone,
  cue card) in frame; Dev's facing from 1.95 m with the aim 60/40 between his head and Marsh's fits Marsh behind him (26 mm).
  Posted 2026-12-28 (Instagram media 18087886250405161; YouTube PENDING, TikTok MANUAL).
- **Data 2026-12-29 (gp04, ~22 h):** no numbers for the 5th day: Windsor.ai still pauses every read (Free plan, 3 accounts connected), so
  no comments and gp04's final vote went to the tie-break (A). Buffer still blocks YouTube/TikTok uploads (22nd day).
- **gp05 = THE ENDING (A: SAVE KYLE, gp04 tied 0-0, tie-break A):** same moment. Hook 'HE SAVED HIM. / ONE CONDITION.' Dev to Marsh: 'Kyle
  helped me. We share the internship.'; Marsh points at Kyle: 'Then he explains it. Right now.'; NEW table-level shot over Kyle's phone and
  cue card: 'I can't. I don't know how it works.'; Ben, smirking: 'Told you. He'll steal it again.'; Dev walks round to Kyle's table and hands
  him the board across it (NEW, over Kyle's shoulder): 'Then learn it. Sand, charcoal, UV lamp.'; Kyle holds the board up to Marsh (NEW): 'Sand,
  charcoal, UV. Dev built it.'; Dev smiles into the lens over Kyle's shoulder (NEW): 'Half an internship. And a second chance.' End card GROUP
  PROJECT · THE ENDING, THE END, WOULD YOU HAVE SAVED HIM? YES / NO. **Clue:** Kyle's phone: his reply under his mum's text, 'HALF OF IT. DEV
  BUILT IT. NOT ME. HE SAVED ME.' Staging: the handover across the front table puts Dev at (KS x + 0.08, 1.8) facing -Y and Kyle at his seat
  facing +Y; over Kyle's shoulder from (KS x + 0.62, 0.3, 1.5) at 26 mm shows Dev's face, the board and Kyle's reaching arm; the table-level
  shot from (KS x + 0.08, 2.15, 1.22) at 24 mm aimed 0.44 m under Kyle's head keeps his face, the phone and the cue card. **Story ended; the
  next run starts a new story.** Posted 2026-12-29 (Instagram media 17894424309479656; YouTube PENDING, TikTok MANUAL).

---
## ARCHIVE (2026-12-20 .. 2026-12-24): "Answer Key" — 3D (Blender) animated drama, viewers vote
Same channel, look, pipeline, format and guardrails as Last $100 / Finders Keepers below. Slugs `ak01-...`, `ak02-a-...`. Arc id
`s3-answer-key` in log.json. Each episode is a standalone **"What would YOU do?"** dilemma with two options (A/B), the stake spoken by
the hero by ~3 s, a big readable prop in the hero's hand in frame 1 (daylight, hero alone walking at the lens), a spoken line in every
shot, and a rewatch clue that is on screen early and named in the pinned comment. Wrap up within ~5 episodes (finale vote, then ending).
**Premise:** Zara, a scholarship first-year at the fictional Halden College, loses her scholarship if she fails tomorrow's Bio 101 final.
Owen, the professor's assistant, rushes through the library and the red ANSWER KEY folder slides off his stack at her feet. Her friend
Jules: "Take a photo. Nobody will know." **Clue:** a second red ANSWER KEY folder already sticks out of Jules's bag on her table (JULES tag).
**Story plan (votes bend it):** give it back -> Owen is grateful, but the answers leak anyway and Zara touched the folder (Jules's copy) /
take a photo -> she aces it, then the professor announces a leak and checks who had the folder. Consequences stack: the scholarship,
why Jules already had a copy, Owen's job. Cheating never pays off without consequences; giving it back is never boring.
**Cast (original characters):**
- **Zara** (19, scholarship first-year): tan-brown skin, near-black hair with a side-swept fringe, long side locks and a high ponytail
  (red hair tie), small gold studs, teal hoodie, light-grey jeans, red sneakers. Anxious, principled, cornered. Voice `af_nova` (caption fill `#9ff0e6`).
  `Char('zara', skin=(0.48, 0.28, 0.17), hair='short', hair_col=(0.025, 0.02, 0.018), top=(0.08, 0.42, 0.45), top_kind='hoodie', pants=(0.55, 0.56, 0.6), shoes=(0.75, 0.1, 0.1), height=0.97, width=0.9, seed=41)` + fringe/side locks/ponytail/studs (ak01 scene3d.py; hair sheen 0.08).
- **Jules** (Zara's friend): light skin, short sandy-brown curls (`buzz`, renders light), green-grey eyes, olive jacket, black jeans, white
  sneakers; smirks. Voice `am_adam` (caption fill `#c8f0a0`). `Char('jules', skin='light', hair='buzz', hair_col=(0.22, 0.13, 0.07), top=(0.3, 0.35, 0.18), top_kind='jacket', pants=(0.05, 0.05, 0.06), shoes=(0.92, 0.92, 0.9), height=1.03, seed=42)`.
- **Owen** (the professor's assistant, PROF. MARSH's TA): pale, ginger short hair, burgundy sweater with a white collar, khakis, brown
  shoes, always carrying a stack of exam papers. Voice `bm_daniel` (caption fill `#ffc4a8`). `Char('owen', skin='pale', hair='short', hair_col=(0.55, 0.22, 0.08), top=(0.45, 0.1, 0.15), top_kind='sweater', pants=(0.6, 0.52, 0.38), shoes=(0.25, 0.15, 0.08), height=1.04, width=0.98, seed=43)` + collar.
- **Prof. Marsh** (from ak02): sixties, brown skin, bald, white jaw beard and moustache, round brass glasses, brown tweed jacket over a white
  shirt, mustard bow tie, grey trousers. Proud, quick to judge. Voice `bm_george` (caption fill `#d8c8ff`). `Char('marsh', skin=(0.3, 0.17, 0.1), hair='none', ...)`
  + beard/glasses/bow tie (ak02 scene3d.py).
- Narrator `am_michael`, third person, short lines.
**Places/props (ak01 scene3d.py/textures.py):** the Halden library by day (fk01's set, x = 400). Red folder 23x31 cm with a label
(ANSWER KEY band on top, FINAL EXAM, BIO 101 · PROF. MARSH, DO NOT OPEN); open folder with the answer sheet (50 questions); Owen's stack;
Zara's SCHOLARSHIP OFFICE · WARNING letter (FAIL THE BIO 101 FINAL = SCHOLARSHIP CANCELLED); Jules's charcoal bag with the second folder.
**Staging that works:** hook prop held in the right hand at `hr + (-0.085, -0.03, 0)` with the arm swung across (`arm_r` y -0.35) so the hand
grips its edge and the folder sits below the face; over-the-shoulder shots from >=0.44 m to the side, with the near character's prop held at
the waist, keep the foreground clear; the across-the-table shot at 30 mm with the camera 0.3 m to the side fits Zara and the bag together.
- **Data 2026-12-21 (ak01, ~22 h, Instagram only):** 133 views, skip 41.2% (fk06 42.2%), avg watch 7.47 s (fk06 9.94 s), 0 votes (5th voted
  episode running). Viewers left at ~7.5 s, just before a shot with nobody at stake (Owen looking for the folder). **From ak02:** a person pays a
  visible price between 6 and 9.5 s, the hook is the whole premise in two lines (cause + consequence), and the vote is about a person, not
  an object. YouTube/TikTok still blocked by Buffer (14th day).
- **ak02 (B: TAKE A PHOTO, ak01 tied 0-0, tie-break B):** Zara photographed the open folder in the library ('One photo. Just this once.'). Prof.
  Marsh gave her a 100% exam ('Perfect score. Your scholarship is safe.'), then held up the red folder ('But someone leaked my answers.') and
  fired Owen in front of the class ('You lost my folder, Owen. You're fired.'). Owen: 'Please. I have a little girl at home.' Jules to Zara: 'Say
  nothing. He takes the blame.' Owen walked out with his things in a box. **Clue:** the results screen: ZARA 50/50 **and JULES 50/50** (next
  best 39). Vote A CONFESS / B STAY QUIET (tie-break A). New set **Lecture Hall 2** (ak02 scene3d.py, x = 460): results screen on the front wall
  (y = +5), red aisle runner, three rows of tables with blue chairs, windows left, door + LECTURE HALL 2 sign at the back (y = -5), six extras
  (`EXTRAS`, parked at AWAY outside the hall shots). Zara sits front row by the aisle (RX-1.0), Jules beside her (RX-1.52).
  Staging: raised forearms come together with a **z** rotation of the shoulder (`arm_l=(-0.7, 0, 0.36)`, `arm_r` mirrored), not y; a phone in
  one hand sits at `hand_l @ (0, 0, -0.045)` + (-0.03, 0.022, 0.045). Marsh/Owen two-shot: 27 mm from 3 m, 0.97 m apart.
- **Data 2026-12-22 (ak02, ~22 h, Instagram only):** 121 views, skip 40.4% (ak01 41.2%), avg watch 7.93 s (ak01 7.47 s), 0 votes (6th voted
  episode running). The firing/plea at 6.3-9.4 s bought ~0.5 s; viewers still leave at ~8 s. Samir's After Closing Reels on the same account:
  skip 21-34%, avg watch 11.8-14.2 s, captions that open on a mystery + 'watch X' clue. **From ak03:** the new question lands before 7.5 s,
  the price is shown (not only said) by 4 s, and the Instagram caption opens on the mystery + clue with the vote line second. Buffer still
  blocks YouTube/TikTok (15th day).
- **ak03 (A: CONFESS, ak02 tied 0-0, tie-break A):** NEW set **Prof. Marsh's office** (ak03 scene3d.py, x = 520): walnut desk (nameplate PROF. E.
  MARSH, green banker lamp, exam stack, pen cup), two bookcases + his diploma on the back wall (y = -2.2), tall window on the left, the door in
  the front wall (y = +2.6) open onto a lit corridor with a notice board. Zara confessed ('It wasn't Owen. I took a photo of the key.'), Marsh
  tore her 100% in two ('Zero. There goes your scholarship.'), Owen got his job back ('My job's back? Because of you?'), Marsh held up the
  results ('Two perfect scores. Did Jules see it?'), Jules in the doorway: 'Zara, don't. They'll expel me.' Marsh: 'The truth, Zara. Did he
  cheat?' **Clue:** the PRINT ROOM slip on the desk: BIO 101 FINAL · ANSWER KEY, COPIES: 2, '1 FOR OWEN', '1 FOR ?'. Vote A TELL THE TRUTH /
  B COVER FOR HIM (tie-break A). **ak04 = the finale vote, ak05 = the ending.** Staging: Zara always faces -Y (rot 0) at the desk, Marsh
  behind it faces +Y (rot pi); a carried box sits low (arms -0.45, elbows -0.9) so the face stays clear; a sheet held up beside a face needs a
  22 mm lens from ~1.3 m to keep both in frame.
- **Data 2026-12-23 (ak03, ~22.5 h, Instagram only):** 125 views, skip **32.2%** (ak02 40.0%, best of the fk/ak run) with the mystery + clue
  caption opener; avg watch fell to 6.66 s (ak02 7.96 s): the stayers left after Owen's happy beat at 4.8-6.4 s. 0 votes (7th voted episode).
  **From ak04:** keep the mystery + clue caption first; no relief beat before 8 s; finale options both defensible (a sympathetic clue for
  the 'bad' side) so people argue. Buffer still blocks YouTube/TikTok (16th day).
- **ak04 (A: TELL THE TRUTH, ak03 tied 0-0, tie-break A) - FINAL VOTE:** office set. Zara slapped **Jules's own red ANSWER KEY folder** on
  Marsh's desk ('He cheated. This was in his bag.'); Marsh held it up: 'His own key. Jules is expelled.' Jules in the doorway, hands together:
  'Zara, please. Say I copied you.' Zara: 'You had a copy. Why push me?' Jules, cold smile: 'If someone got caught, it had to be you.' Marsh:
  'Your retake, Zara. Or you take his blame.' **Clue:** a yellow sticky note on Jules's folder in his hand: 'IF I FAIL, DAD CUTS ME OFF. - J'.
  Vote A SAVE YOURSELF / B SAVE JULES (tie-break A). **ak05 = the ending** (A: she takes the retake and earns it, Jules faces it; B: she
  takes his blame, then the note's story). Staging: a folder held up beside Marsh's face from the low desk-height camera on +X uses his
  **left** hand (`arm_l=(-0.65, 0.1, 0)`, elbow -1.05, folder at `hand_l + (0.06, 0.05, 0.09)`), camera aimed between head and folder.
  Owen not shown in ak04 (job back since ak03).
- **Data 2026-12-24 (ak04, ~22 h, Instagram only):** 121 views, skip 35.9% (ak03 32.2%), avg watch 7.62 s (ak03 6.66 s): removing the early
  relief beat bought ~1 s. 0 votes (8th voted episode running). Buffer still blocks YouTube/TikTok (17th day). **From ak05:** payoff only
  after 9.4 s; the ending question is one word, YES/NO, about the viewer ('WOULD YOU HAVE SAVED YOURSELF?').
- **ak05 = THE ENDING (A: SAVE YOURSELF, ak04 tied 0-0, tie-break A):** office: Zara: 'I'll take the retake. Not his blame.' Marsh holds up
  Jules's folder: 'Then Jules is expelled. Today.' Jules in the doorway: 'Zara, please. My dad will cut me off.' Zara: 'You'd have let me take
  the fall.' Jules, cold: 'Then we're done. Enjoy it.' and walks out. Lecture Hall 2, the retake, the seat beside her empty (RETAKE · JULES
  card): Marsh hands her the marked paper: 'Forty-one. You passed. Scholarship kept.' Zara smiles into the lens holding it up ('Not perfect.
  But this time, it's hers.'). **Clue:** the retake on her table: 41/50 PASS, 'EARNED. - E.M.' in Marsh's hand. End card WOULD YOU HAVE
  SAVED YOURSELF? YES / NO. Posted 2026-12-24 (Instagram https://www.instagram.com/reel/DhWFl2rpC7q/). **Answer Key ends here; the next run starts a new story (Ep 1).**

---
## ARCHIVE (2026-12-14 .. 2026-12-19): "Finders Keepers" — 3D (Blender) animated drama, viewers vote
Same channel, look, pipeline, format and guardrails as Last $100 below (it ended 2026-12-13 with lh07). Slugs `fk01-...`,
`fk02-a-...`. Arc id `s2-finders-keepers` in log.json. Each episode is a standalone **"What would YOU do?"** moral dilemma
with two options (A/B) and a spoken emotional stake in the first 3-4 s.
**Premise:** Nia, a broke first-year at the fictional Halden College, is $400 short on rent due Friday. Chloe, the rich
girl who mocks her every day, drops her wallet in the library: $500 cash. Nobody saw Nia pick it up... except the ceiling
camera (the clue). Vote A GIVE IT BACK / B KEEP IT.
**Story plan (votes bend it; 5-7 episodes):** give it back -> Chloe counts it and accuses her of taking some anyway / or
is shaken that the girl she mocked was honest; keep it -> rent paid, then the library posts the camera footage and Chloe
starts hunting the thief. Consequences stack: the rent, Chloe's own secret (her family's money trouble: the $500 was her
rent too), the library job Nia needs, a friend who saw. The finale vote decides the ending; keeping it is never shown as
paying off without consequences, giving it back is never boring.
**Cast (original characters):**
- **Nia** (19, first-year, works evenings shelving at the library): dark brown skin, black curly hair in a high puff, small gold
  ball earrings, mustard-yellow jacket, black jeans, white sneakers. Quiet, proud, tired. Voice `af_heart` (caption fill `#ffe08a`).
  `Char('nia', skin=(0.27, 0.15, 0.09), hair='curly', top=(0.8, 0.56, 0.1), top_kind='jacket', pants=(0.03, 0.03, 0.035), shoes=(0.9, 0.9, 0.88), height=0.96, width=0.9, seed=21)`
  + the puff (34 curl spheres on top) and earrings (fk01 scene3d.py); hair sheen 0.08 so it reads black, not grey.
- **Chloe Vance**: rich, popular, cruel with a smile. Pale skin, blue eyes, long platinum-blonde hair with a side-swept fringe,
  gold hoops, pink jacket with a cream scarf, light-blue jeans, white sneakers, a pink wallet with a gold clasp. Voice `af_bella`
  (caption fill `#ffc0dc`). `Char('chloe', skin='pale', hair='short', hair_col=(0.8, 0.64, 0.34), top=(0.85, 0.42, 0.58), top_kind='jacket', pants=(0.62, 0.68, 0.8), shoes=(0.95, 0.95, 0.93), width=0.92, seed=22)` + long hair/fringe (fk01).
- **Ms. Pell** (from fk04), head librarian, Nia's boss: sixties, grey hair in a bun, navy cardigan, grey trousers, black shoes,
  a red lanyard with her HALDEN staff card, carries a clipboard (INCIDENT REPORT). Stern, fair. Voice `bf_emma` (caption fill `#b8d4ff`).
  `Char('pell', skin=(0.68, 0.47, 0.36), hair='short', hair_col=(0.17, 0.165, 0.16), top=(0.1, 0.13, 0.27), top_kind='jacket', pants=(0.32, 0.32, 0.34), shoes=(0.05, 0.05, 0.05), height=0.97, width=1.05, seed=31)` + bun/lanyard/card (fk04 scene3d.py).
- Narrator `am_michael`, third person, short lines.
**Places:** the Halden College library by day (fk01 scene3d.py, x = 400): an aisle between tall bookcases (book-spine
textures) opening onto a sunlit reading room with three tall windows on the back wall (HALDEN LIBRARY sign above) and two
on the left, long tables with green banker lamps, a **ceiling camera dome with a red light** over the reading room.
Lighting that reads well: exposure -0.85, window area lights 160/110, ceiling panels 45, a soft KEY area light that follows the
active camera (keyed). Props: Chloe's pink wallet (closed / open with five fictional $100 notes and her HALDEN COLLEGE ID),
Nia's FINAL NOTICE (rent $650, paid $250, owed $400).
**Lessons from building fk01:** a camera placed where a character later stands renders the inside of their mesh (a pink
frame): route walkers away from every camera of the shots they pass through; window frame boxes in front of emissive
window planes hide the sky (put frames behind the plane).

---
## ARCHIVE (2026-12-07 .. 2026-12-13): "Last $100" — 3D (Blender) animated drama, viewers vote
Samir, 2026-12-07: switch to the Blender look and a new short story. "A college student gets bullied and rejected by
his best friend because he's poor; then he has a choice: find work, gamble the last $100 he has, or risk it on trading.
**Before every episode, analyse how the videos performed and use the results to keep making the video better.**"
Night Shift Rules (horror, 2D) is archived below: Fernhill Gas stopped after fg01 by Samir's choice; its learnings still apply.

**Format:** 9:16, 20 s, 30 fps, narrated, captions burned in, one vote per episode with **three options (A/B/C)** where the
story offers three, else A/B. Episode = hook (0-1.5 s) -> 4-6 story shots -> peak moment ~11.5 s with the banner
"A, B OR C? COMMENT NOW" -> vote card 13.6-18.4 s (`frames3d.vote_card`) -> 1 s clue rewatch -> 0.5 s loop into frame 1.
**Look:** stylised 3D "toy figure" characters rendered in Blender/Cycles (`engine3d/lib3d.py`: `Char`, sets built from
primitives, AgX colour, depth of field, motion blur, wet/glossy floors, soft area lights), 540x960 render upscaled to
1080x1920 with a soft bloom (`engine/frames3d.py`). Bebas Neue captions, white with a **gold** highlight (`#ffcc33`);
character lines captioned in quotes with their own tint (`fill`). Badge "NEW STORY · EP 1", then "EP n · YOU VOTED: X".
**Pipeline:** `episodes/<slug>/scene3d.py` (sets, characters, `state(t)`, `SHOTS` with frame step 1 for fast motion and
2 for calm shots) -> `tools/render3d.py <ep> stills ...` to check -> `tools/render3d.py <ep> frames` (~17-22 s per frame
on this 2-core machine, resumable) -> `episode.py` draws the frames with `frames3d.draw` under the hook, captions, banner
and vote card -> `tools/build.py` as usual (narration, 2D compositing over the frames, sound, mux).
Budget: ~250-280 rendered frames per episode (~80-95 min). Reuse a rendered frame for the vote-card background and render
the clue as one still.
**Voices:** narrator `am_michael` (third person, short lines). Trent `am_puck`, Jay `am_liam`, Eli `am_eric` (from lh04), Mom `af_sarah`
(heard on the phone only), Rosa `af_kore`. New characters get a voice here.

### Cast (original characters; one-line looks so every episode matches)
- **Eli** (19, first-year at the fictional Halden College): brown skin, dark curly hair, faded grey hoodie, worn jeans,
  grey sneakers with a split toe and silver duct tape. Kind, quiet. `Char('eli', skin='brown', hair='curly', top=(0.33, 0.34, 0.36), worn_shoes=True, seed=3)`
- **Jay**: Eli's best friend since childhood, now in with the popular crowd. Light skin, short brown buzz cut, navy
  jacket with cream sleeves, khakis, clean white sneakers. Guilty, not cruel.
- **Trent**: the bully. Tall, pale, blond quiff, dark green jacket, black jeans, white sneakers. Films Eli on his phone.
  Two hangers-on (red jacket / black jacket).
- **Mom** (not shown yet): works double shifts back home. Her last $100 is in Eli's wallet with a note:
  "FOR EMERGENCIES ONLY. PROMISE ME YOU WON'T DO WHAT YOUR DAD DID. LOVE YOU. - MOM" (Dad gambled; never shown).
- **Rosa** (from lh04): owner of Rosa's Diner, fifties, warm but blunt. Tan skin, short salt-and-pepper hair with a small bun,
  maroon top under a white apron, red name tag. `Char('rosa', skin='tan', hair='short', hair_col=(0.3, 0.28, 0.27), top=(0.4, 0.08, 0.1), top_kind='jacket', height=0.95, width=1.12, seed=7)` + apron/bun/tag (lh04 scene3d.py).
- Places: cafeteria (big daylight windows, tiled floor), locker hallway (blue-grey lockers, fluorescent panels), Eli's
  dorm room at night (rain on the window, desk lamp, bed), Rosa's Diner (fictional) if he takes the job.

### Story plan (votes bend it; 5-7 episodes)
1. lh01: bullied, Jay walks away, Mom's last $100. Vote A job / B gamble / C trade.
2. The voted path plays out honestly, with a new problem and a new choice: job -> exhausting night shift at Rosa's Diner,
   the owner offers extra pay for something shady / Trent shows up as a customer; gamble -> he wins once ($200), then the
   pull to go again; trade -> his $100 jumps to $160 overnight, then crashes. Each episode ends on its own vote.
3-5. Consequences stack: money, Jay coming back or not, Trent's video going viral, Mom finding out.
6-7. Finale vote decides the ending.

### Guardrails for this story (hard rules, on top of the general ones below)
- Fiction only, original characters, fictional college/diner/apps ("LUCKY SPIN", "NOVA COIN"): no real casinos, betting
  sites, brokers, exchanges, coins, banks, brands or logos; the $100 note is a fictional design, never a real banknote.
- Gambling and trading are shown honestly as risky: no "easy money" message, no strategies, odds, tips or links; a win is
  never shown as a reliable way out, and losses have real consequences. Descriptions carry "Not financial advice."
- Bullying is shown as wrong (no slurs, no violence beyond a knocked tray or a shove, no self-harm themes); Eli is never
  humiliated for laughs, the camera stays on his side.
- PG: no sexual content, drugs, weapons or graphic injury.

### Learnings that carry over (see the data notes below)
- The first 3 s decide reach: frame 1 is a person/face in motion toward the camera with the hook text; best TikTok 3 s
  hold so far was 61% (ep003). Cut every <=2 s until 8 s.
- YouTube is the channel that works (~1-1.8k views per Short, nearly all the votes). Judge each episode on YouTube first.
- Each episode must stand alone for a cold viewer (data note 26-27): a new viewer understands it with no earlier episode.
- TikTok's reach has been capped at ~250 views since 2026-12-03 regardless of format; test a manual app upload with a
  trending sound before blaming the video.
- **Data 2026-12-08 (lh01, ~24 h):** drama holds far better than horror: TikTok 3 s hold 35% (fg01 19%), avg watch 10.2 s
  (51% of 20 s), IG skip 44% (fg01 60%). Reach unchanged (TikTok 255, IG 118; YouTube 12 views at ~8 h per Buffer,
  unconfirmed). The 60 s anime cut lost everywhere (TikTok 3.35 s avg = 6%): **keep 20 s.** Still 69% -> 35% between 1 s
  and 3 s, so from lh02 the hook is a **number that changes** ("$100 TO $160. / OVERNIGHT.") with a hard cut to the payoff
  by 1.5 s, titles lead with the number + an open loop ("... Then..."), options are 2-3 words, vote card footer
  "FOLLOW SO YOU SEE EP n+1". Votes: lh01 got 1 (TikTok, C).
- **Phones in 3D (lh02):** `held_phone` + `hold()` in lh02's scene3d.py place a phone in Eli's hand(s) each frame with its
  glow on his face; `pov_phone` builds the POV phone with swappable screens. NOVA COIN screens + Mom's text are in lh02's
  textures.py. Brows: in `Char.pose`, positive `brow_tilt` reads ANGRY on screen, negative reads sad/worried.
- **Mom texts** (lh02): "STILL HAVE THE $100 SAFE? WORKING A DOUBLE TONIGHT. LOVE YOU ♥". She doesn't know he traded it.
- **Data 2026-12-09 (lh02, ~22 h):** the number hook lifted TikTok 1 s 69% -> 78% and 2 s 50% -> 56%, then half left
  between 2 s and 3 s (56% -> 28%) on the static POV phone screen at 1.5-2.9 s; after 5 s it held better than lh01 (8 s
  17% vs 12%, full watch 7.8% vs 3%). IG flat (120 views, skip 43%). **YouTube has collapsed since the switch:** lh01 23
  views at ~32 h, lh02 38 at ~6 h (Buffer), vs 454-1,218 for the last horror Shorts. 0 votes on lh02 (three options),
  so it went to the tie-break (A, SELL IT). **From lh03: no object/phone-screen shot before 5 s** (the 1.5 s cut is a
  person moving toward the camera; numbers live in the hook text and captions), **two options (A/B)** with short personal
  stakes, and YouTube titles lead with the emotional stake + the villain, not the money.
- **lh03 props:** Trent's post on CLIPZ (fictional video app, `@TRENT.V`, "BROKE BOY LOST HIS MOM'S $100 LOL", views
  2.1K -> 9.8K -> 31K); top comment `ROSAS_DINER: WE'RE HIRING. ASK FOR ROSA.` (the clue that sets up Rosa's Diner);
  Mom's incoming call with "3 MISSED CALLS". Eli now has $52.10 (sold), Jay laughed along with Trent's crew.

- **lh04 (Rosa's Diner):** set in lh04's scene3d.py (x = 300): black/white checker floor, red counter with chrome trim and 5 red
  stools, menu board 'ROSA'S', pie case, coffee machine, window booth (red benches) on the left wall with the bright street
  behind, front door with a NOW HIRING / ASK FOR ROSA sign, staff board on the right wall: ROSA - OWNER, **JAY - LINE COOK**
  (clue: Jay works there too), NEW GUY ?. Mom now knows: 'I'm not angry about the money. I'm scared you'll end up like your dad.'
  Eli works at Rosa's; his first table is Trent's booth (Trent filming again). Lighting that reads well: sun 110, pendants 38.
- **Data 2026-12-10 (lh03, ~21 h, Instagram only):** skip 30.6% (best of the series; lh02 42.6%, lh01 43.9%), avg watch 7.96 s
  (lh02 7.15 s): the face-into-the-lens hook with a person moving at the camera by 1.5 s and no phone screen before 5 s works.
  Keep it, and from lh04 **no POV phone-screen shots at all** (calls on speaker, faces only). lh03 never reached YouTube/TikTok
  (Buffer upload permission), so reach stays the bottleneck. 0 votes again: vote questions now name the villain
  ('HIS FIRST TABLE IS TRENT') with two-word verb options.
- **Data 2026-12-11 (lh04, ~22 h, Instagram only):** avg watch **14.04 s = 70% of 20 s** (lh03 7.96 s, lh02 7.15 s) and the most views
  of the series (142): character dialogue (Mom on speaker, Rosa, Trent), faces only, and a fresh bright location at 7.4 s keep
  viewers to the end. Skip 33.6% (lh03 30.6%): lh04's dark, seated opener held the first 3 s slightly worse than lh03's moving one,
  so from lh05 frame 1 is bright and moving (Eli walking at the camera). 0 votes for the 4th episode running (Instagram has never
  given this account a real comment; YouTube/TikTok blocked by Buffer): votes now ask the viewer a moral dilemma ('WHAT WOULD YOU
  DO?' DELETE IT / GIVE IT BACK).
- **lh05 (Rosa's Diner kitchen):** new kitchen doorway on the diner's right wall (y 1.5-2.7): red swing doors with porthole windows,
  KITCHEN plate above, bright steel kitchen behind (lh05 scene3d.py). Jay at work: white apron + white cook cap
  (`cyl('jayCap', 0.135, 0.12, (0, 0.01, 0.11))` on his head), towel. Eli at work: dark waist apron + red name tag. Trent spilled
  coffee on purpose, Jay came out and wiped the table beside Eli, Trent stormed out and **left his phone on the booth bench, still
  recording** (red REC light; it filmed the spill). Jay's voice when he speaks: `am_liam`.
- **Data 2026-12-12 (lh05, ~22 h, Instagram only):** avg watch fell to **6.49 s** (lh04 14.04 s) and skip rose to 38.8% (lh04 33.6%,
  lh03 30.6%) on similar reach (126 views). lh05 was action with short taunts and a silent beat; lh04 had an emotional stake spoken
  out loud. From lh06: **a spoken line in every shot (no silent beats), one emotional line per episode, and stake + twist hooks**
  like lh03's ('HIS BULLY'S PHONE. / HE GAVE IT BACK.'). 0 votes for the 5th episode (Buffer still blocks YouTube/TikTok).
- **lh06 (finale vote):** Eli gave Trent his phone back ('No. I'm not you.'). New night set outside Rosa's Diner (lh06 scene3d.py,
  x = 330): wet sidewalk, glowing diner windows, pink neon ROSA'S / DINER · OPEN LATE, CLOSED sign in the door, streetlamp, street
  across the road. Diner's glass front door now swings (hinge at the doorway's left edge). Jay off work: navy jacket, cream sleeves,
  no apron. Staff board now: NEW GUY crossed out, **ELI** written in by hand, sticky note 'SORRY - J'. Vote decides the ending
  (lh07): A FORGIVE HIM / B WALK AWAY. **Trent's hair fix:** the `swoop` cap z-fights with his face (hair-coloured blotches on
  the face); lh06's scene3d.py tucks the cap's front-lower verts inside the skull right after `Char('trent', ...)`. Copy it.
- **Data 2026-12-13 (lh06, ~22.5 h, Instagram only):** skip **48.8%**, the worst of the series (lh05 38.8%, lh04 33.6%, lh03 30.6%), on
  the usual reach (142 views); avg watch 6.95 s (lh05 6.49 s, lh04 14.04 s). lh06 opened on the villain (Trent bursting through the door);
  the Eli-face-into-the-lens openers skip least. **Rule: frame 1 is always the hero's face moving at the lens, never the villain.** The
  emotional line must come early and run through the middle (lh04: Mom from 1.5 s), not be saved for 10 s. 0 votes for the 6th episode.
- **lh07 (THE ENDING, lh06's vote tied 0-0, tie-break A: FORGIVE HIM):** Eli forgave Jay under the neon ('Took you long enough.'), Jay:
  'Let's earn back your mom's hundred.' Two weeks of double shifts side by side at Rosa's; Rosa handed Eli his first pay envelope ('Payday.
  You earned every cent.'); in the window booth Mom's $100 note went back into his wallet next to her note; Mom on speaker: 'You kept your
  promise. I'm so proud of you.' End card THE END + 'WOULD YOU HAVE FORGIVEN JAY?' YES / NO + 'FOLLOW FOR THE NEXT STORY'. Staff board:
  ELI's printed tag (WAITER), sticky notes SORRY - J and THANKS - E. Props in lh07's scene3d.py: `add_smile(ch)` adds a smiling mouth
  (`pose(mouth='smile')`), wallet + fictional $100 note, PAY envelope, phone on speaker lying on a table. The window-booth sits right by
  the `r_sun` light: drop it to ~18 for booth shots (lh07 keys it via ENERGY) or faces wash out pale. 9:16 profile two-shots across the
  booth don't fit (heads fall off the frame edges): shoot over a shoulder instead. **Last $100 is finished: the next run writes a new
  story (see the archive's learnings and the data notes above) and builds its Ep 1.**

- **Data 2026-12-14 (lh07 ending, ~23 h, Instagram only):** **803 views** (5.5x the series' usual 118-145) and **10 likes** (the
  most any Last $100 Reel got was 2), but skip 53.4% and avg watch 5.11 s (lh06 6.84 s). The resolved, emotional ending got
  Instagram to push it further even though its dark night opener lost half the viewers in 3 s. Bright daytime openers with the
  hero walking at the lens skip least (lh03 30.6%, lh04 33.6%) vs night/villain openers (lh07 53.4%, lh06 50%). **From fk01:**
  frame 1 in daylight with the hero's face moving at the lens; a standalone moral dilemma ("What would YOU do?") with the
  stake spoken by the hero by ~3 s; a new story (EP 1) instead of a part 8. YouTube/TikTok still blocked by Buffer (6th day).
- **fk02 (A: GIVE IT BACK, 2-0 on Instagram):** in the aisle Nia handed Chloe her wallet ('You dropped this. It's all there.'); Chloe
  counted **four** $100 notes ('Four hundred? There were five.'), pointed: 'You took a hundred. Thief!' Nia: 'I needed it. I still gave
  it back.' Chloe: 'Tell the library. Bye-bye, job.' and stormed off with the wallet. **Clue:** the fifth fictional $100 note lies on the
  floor by Chloe's feet (x = LX + 0.42, y = -1.75; it slipped out when she opened the wallet), seen from the ceiling camera (CCTV shot from the dome, 19 mm, REC /
  CAM 3 · LIBRARY overlay in episode.py). Vote A CHECK THE CAMERA / B PAY HER $100. Staging that works in the 1.5 m aisle: Nia at
  (LX-0.05, -1.35) facing -Y, Chloe at (LX+0.05, -2.15) facing +Y; for the speaker's face put the camera on the far side of the aisle
  (x ±0.6-0.7) so the other character falls outside the narrow 9:16 frame instead of filling it with a blurred shoulder.
- **Data 2026-12-15 (fk01, ~22 h, Instagram only):** 129 views, skip 38.7% (lh07 53.5%, lh06 50%), avg watch 7.40 s, and **2 real votes
  (both A)** within 3 h: the first viewer votes Instagram ever gave this account. Keep the standalone two-option 'What would YOU do?'
  dilemma and the daylight hero-walk opener. Samir's own horror Short (2026-12-14) got 1,162 YouTube views and skipped only 20.2% on
  Instagram: reach is blocked by Buffer (no YouTube/TikTok uploads since 2026-12-08), not by the videos.
- **Data 2026-12-16 (fk02, ~21 h, Instagram only):** 137 views, skip **36.1%** (best of Finders Keepers; fk01 38.1%), avg watch 7.68 s
  (fk01 7.63 s): viewers leave at ~7-8 s, before fk02's 9.4 s CCTV reveal. **0 votes** on CHECK THE CAMERA / PAY HER $100 (fk01's
  GIVE IT BACK / KEEP IT drew 3 voters). **From fk03:** vote options are a gut moral choice (revenge / mercy, keep / give), never a
  procedure; the payoff of the last vote lands by ~5 s and the new twist by ~7 s. Tie-break picked A (CHECK THE CAMERA).
- **fk03 (A: CHECK THE CAMERA):** new **staff office** set (fk03 scene3d.py, x = 430): grey-blue carpet, desk with a CCTV monitor
  (`mon_play.png` HALDEN SECURITY · PLAYBACK / `mon_send.png` SHARE CLIP · SEND TO: ALL HALDEN STUDENTS), black office chair (Nia sits
  facing +Y), rota board (NIA 6-10PM Mon/Wed/Thu) and STAFF ONLY sign by the door, shelves of lost-property boxes, window on the left.
  The playback (CAM 3, ZOOM 4X) showed the fifth $100 slip out of Chloe's own open wallet. Chloe cracked: 'That was my rent too. Dad lost
  everything.' / 'Please. Don't show anyone.' **Clue:** Chloe's phone on the desk: DAD 'SORRY SWEETHEART. THE CARD'S CANCELLED. I CAN'T
  SEND RENT THIS MONTH.' + LANDLORD 'FRIDAY OR YOU'RE OUT.' (both girls' rent is due Friday). Vote A SHOW EVERYONE / B KEEP IT QUIET.
  Cameras in front of the seated Nia must sit >=0.6 m to the side of the monitor or it fills half the frame.
- **Data 2026-12-17 (fk03, ~21 h, Instagram only):** skip **51.3%** (fk02 36.1%, fk01 38.1%), avg watch 5.72 s (fk02 7.68 s), 123 views,
  0 votes (2nd episode running). fk03's frame 1 had Chloe walking behind Nia and a hook that needs earlier episodes ('CAMERA SAW IT.'):
  same failure as lh06. Samir's own standalone 'After Closing' horror Reels (2026-12-17) skip 23-34% and hold 12-13.6 s, Ep 01 375 views.
  **Rule (again): frame 1 = the hero ALONE moving at the lens, and the hook is a complete premise a cold viewer gets in one line**
  ('SHE KEPT HER SECRET. / THEN SHE GOT FIRED.'). Vote options stay gut choices (SAVE YOUR JOB / KEEP YOUR PROMISE).
- **fk04 (B: KEEP IT QUIET, fk03 tied 0-0, tie-break B):** Nia cancelled the send ('No. I'm not sending it.'); Chloe: 'Why would you do that
  for me?' Nia: 'Because I know what Friday feels like.' **Ms. Pell** (head librarian, new) walked in with Chloe's INCIDENT REPORT (THEFT $100,
  STAFF: NIA, BY: CHLOE VANCE): 'Nia. Chloe reported you for theft.' / 'Hand in your keys. You're done here.' Chloe looked down and said nothing.
  **Clue:** the monitor: CLIP NOT SENT · SAVED TO THIS COMPUTER: CAM3_14-14_PROOF.MP4. Vote A SAVE YOUR JOB / B KEEP YOUR PROMISE.
  Office additions (fk04 scene3d.py): the front wall now has a doorway with a door on a hinge empty (`HINGE`, swings into the room) and the
  library corridor behind it (bookcase, warm light); Nia's office chair swivels (`ch_o` keyed with her root). Grey hair renders very light
  under the office key: it reads as a cap; darker `hair_col` barely changes it (AgX).
- **Data 2026-12-18 (fk04, ~22 h, Instagram only):** avg watch **8.39 s** (best of Finders Keepers; fk03 5.64 s, fk02 7.68 s), skip 45.5%
  (fk03 52.1%, fk01/fk02 36-38%), 131 views, **0 votes for the 3rd episode running**. The cold-viewer premise hook + hero alone + twist at
  6.4 s works for watch time; part-N episodes stay flat at 123-137 views. **From fk05:** the story is wrapped up fast (fk05 = FINAL VOTE,
  fk06 = the ending, then a new story), and frame 1 carries a story prop in the hero's hand (fk01/fk02 opened with the wallet in hand and
  skipped 36-38%; empty-handed fk03/fk04 45-52%).
- **fk05 (A: SAVE YOUR JOB, fk04 tied 0-0, tie-break A; FINAL VOTE):** in the office (door open), Nia played Ms. Pell the CAM 3 clip ('Wait.
  Watch the camera first.'). Pell: 'It fell out of her own wallet.' / 'You never took a cent. Keep your keys.' (Nia smiles). Pell turned on
  Chloe: 'Miss Vance. A false report means expulsion.' Chloe: 'Please. I'll lose everything.' Pell to Nia: 'Your call, Nia. Do I report her?'
  **Clue:** Chloe's phone on the desk (LANDLORD 'FRIDAY OR YOU'RE OUT.'). Vote A REPORT HER / B LET HER GO (tie-break B). Nia's STAFF keys
  (yellow tag, `KEYS` in fk05 scene3d.py) in the hook read only as a pale tag at 540x960. Pell's clipboard held at the chest hides her face in
  wide shots: in fk05 it lies on the desk. Reaction close-ups of a seated character facing a standing one: camera at 0.85 m along her gaze
  and 0.6 m to the side, or the standing character fills the frame.
- **Data 2026-12-19 (fk05 FINAL VOTE, ~22 h, Instagram only):** 122 views, skip 43.1% (fk04 45.5%), avg watch 7.15 s (fk04 8.39 s), 0 likes,
  **0 votes for the 4th episode running** (tie-break B: LET HER GO). 'FINAL VOTE' framing did not move reach; part-N episodes sit at 122-137
  views while lh07's ending reached 805. The keys prop helped a little (43.1% vs 45.5-52% empty-handed) but small props read poorly at
  540x960: **a frame-1 prop must be big (wallet, clipboard), not keys.** Late B votes: one Instagram user commented 'B' 12 times on fk01
  after its count (votes.py counts one per person). Samir's own After Closing Shorts on the same YouTube channel: 1,290 / 1,090 / 578 views,
  so the 12-day Buffer upload block (since 2026-12-08) is what caps reach.
- **fk06 (THE ENDING, fk05 tied 0-0, tie-break B: LET HER GO):** Nia to Pell: 'Don't report her. Let her go.' Pell tore up the INCIDENT REPORT
  ('Your call. Then this never happened.'). Chloe: 'Why? I lied about you.' Nia: 'Because your rent's due Friday too.' Pell: 'Then you'll
  both earn it. Shifts start tonight.' Nia and Chloe (now wearing a red staff lanyard) walked the aisle with armfuls of books; Chloe: 'Your
  jacket's actually nice.' Nia: 'Lost and found.' (callback to fk01's taunt). End card WOULD YOU HAVE LET HER GO? YES / NO. Clue: the office
  rota with CHLOE written in by hand in blue (TUE, WED with NIA, FRI) and a pink sticky note THANK YOU. - C. Props in fk06 scene3d.py:
  `REP_L/REP_R` (report halves held in front of Pell), `ROTA2`, Chloe's `LAN` lanyard, `BOOKS` armfuls, `add_smile(pell)`. Staging: a camera
  in front of a standing Pell looks over the seated Nia's head, so props held at Pell's chest hide behind it: raise them and put the
  camera >=0.6 m to the side. **Finders Keepers is finished: the next run writes a new story (keep: daylight hero-walk opener with a
  BIG prop, standalone 'What would YOU do?' dilemma, spoken stake by 3 s, endings within ~6 episodes) and builds its Ep 1.**
- **Data 2026-12-20 (fk06 ending, ~23.5 h, Instagram only):** 133 views, skip 42.6%, avg watch **9.98 s** (best of Finders Keepers; fk05
  7.15 s), 0 likes/shares/YES-NO comments. Unlike lh07 (805 views) the ending did not travel, so endings alone don't buy reach. fk06's
  beats (a line in every shot, twist at 7.9 s, new location at 9.4 s) held best: Answer Key keeps them. Buffer upload block: 13th day.
---
# ARCHIVE: Night Shift Rules (horror lane, 2026-11-29 .. 2026-12-06)

**Format:** YouTube Shorts / TikTok / Instagram Reels, 9:16 1080×1920, 30 fps, 30–38 s, narrated, captions burned in.
**Look (horror):** stylised 2D drawn in code (skia + `engine/horror.py`): near-black frames lit by a flashlight circle
(`darkness`, `dust`), flickering fluorescent corridors (`corridor`, `flicker`), CCTV footage (`cctv`), RGB-split glitch on
every scare (`glitch`), peephole lens (`peephole_mask`), the Visitor (`visitor`, `scare_face`), neon (`neon_text`),
handwritten notes (`note`). Bebas Neue captions: white with one **red** highlight word (`style.hl_col "#ff2b2b"`); lines
spoken by the Visitor are captioned in red with quotes (`fill`). Series badge top-left for the first ~3 s
(`style.badge "NIGHT SHIFT RULES · EP n"`).
**Voices:** narrator Kokoro `am_michael`, second person ("you"), short sentences. The Visitor: `bm_lewis`, `pitch -3`
to `-4`, `fx "whisper"`. Sound: `buzz` hum bed, `knock`, `creak`, `static`, `riser`, `sting` on every jump scare,
low dissonant `drone_hz` (~41–46 Hz). No crowd (`crowd [[0, 0]]`).

## Night Shift Rules: world and cast
- **You (POV, never shown clearly):** the new night-shift clerk at the Wren Motel. Seen only as a flashlight beam, hands,
  or a small silhouette in the office window (`kit='guard'`: navy shirt).
- **The Wren Motel:** a fictional roadside motel, 12 rooms, red neon "WREN MOTEL" sign with a flickering green
  "VACANCY", one long carpeted hallway (red carpet, sickly olive wallpaper, red EXIT sign at the far end), the front office
  with a heavy wooden door, peephole, lever handle, chain.
- **Mr. Hale:** the manager: short, a little stooped, round glasses, bushy grey eyebrows, kind tired face, the same brown
  cardigan, white shirt, grey trousers, **a key ring on his belt**. Normal human proportions (the Visitor's are wrong). He wrote the rules note. Rarely seen; maybe never truly.
- **Character art lives in `engine/characters.py`** (hand-drawn bezier designs, not the old stick puppets):
  `visitor(c, x, y, h, t, view='back'|'front', arm, head_turn, light, rim_a)` with h ≈ `cam.s(Z, 2.25)`;
  `hale(c, x, y, h, t, view)` with h ≈ `cam.s(Z, 1.7)`; `pov_hand(...)` for your flashlight hand. Always use these for
  full-body shots; `horror.scare_face` for face close-ups. Check `/tmp` character sheets against these before rendering.
- **The Visitor:** wears Hale's shape: grey hair, brown cardigan, but too tall and too thin (`visitor(..., stretch 1.18,
  thin 0.82)`). From behind it looks like Hale. Its face (`scare_face`): long and grey-pale, uneven hollow eyes with
  pinpoint pupils, a thin grin that runs past the cheeks. It imitates voices.
- **The Rules note** (`RULES` in ns01's episode.py): 1. Never open the office door after 3 a.m. 2. Room 9 is empty; if its
  light is on, don't look. 3. If someone says your name, don't answer. Signed "- HALE". **P.S. I always have my key.**
  Later episodes can reveal more rules (a torn-off bottom half of the note, rules scratched into a wall, etc).
- **Hale's key ring:** a brass ring with 12 keys, each with a paper tag (1-12). Key 9 is missing; only its tag is left
  (ns02-a). `horror.key_ring` / `key_ring_gap`.
- **Room 9:** right-hand door at z=15 in `corridor` (its number plate is drawn by `horror.room_door`). Inside (CAM 07):
  bed, nightstand, lamp, a beige phone whose receiver can hang off the stand (`horror.room9_cam`). The office has a beige
  desk phone with a green LCD caller display (`horror.desk_phone`) and a CRT security monitor (`horror.crt` + `offscreen`).
- The Wren Motel exterior (`horror.motel_front`): long low block of rooms, pole sign with red neon WREN / MOTEL and a
  green VACANCY; the parking lot camera CAM 01 (`horror.lot_cam`) has a sodium lamp on a pole; Hale's car is a boxy
  dark-grey old sedan (`horror.car`). Office deadbolt close-up `horror.deadbolt`; door forced open on its chain
  `horror.door_chain_gap`; the torn bottom half of Hale's note `horror.torn_note` (ns03-a: rules 4 and 5);
  caller-ID close-up `horror.lcd_close`. `room9_cam(lamp=0)` = Room 9 dark.
- ns04 props/places (`engine/horror.py`): `lot_pov` (eye-level across the rainy lot, Hale beside his car, `hale_back`),
  `shadow_check` (Hale's shoes with no shadow next to the tyre's long shadow), `ignition` (car keys with a "CAR" tag),
  `door_fingers` (its long grey fingers round the door edge), `wall_clock`, `under_door` (shoes + shadows in the gap),
  `office_window` (the office's back window with venetian blinds), `scare_face(glasses=1)` (its face behind Hale's glasses).
- **The real Mr. Hale's voice** (ns04-b): Kokoro `bm_george`, pitch -1, no whisper, white captions. The Visitor imitating
  him stays `bm_lewis` + whisper, red captions. **Shadow rule:** the real Hale casts a shadow; the thing wearing him doesn't.
- ns05 props/places (`engine/horror.py`): `doorway` (a door swung open onto a lit hallway or onto Room 9's lamp light,
  Hale or the Visitor standing in it, long shadow toward you), `ceiling_tube` (office fluorescent popping out),
  `office_dark` (the office by flashlight only; a real Hale throws a hard shadow on the wall, the copy throws none:
  `silhouette` helper), `keys_on_carpet` (Hale's key ring in front of Room 9; the light strip under its door).
  In "which one is real" moments both Hales speak in Hale's real voice (`bm_george`, white captions); the shadow is the tell.
- ns06 (finale) props/places (`engine/horror.py`): `reach_hand` (a hand reaching down into frame: `kind='you'` navy
  sleeve, `kind='it'` the Visitor's grey hand with fingers far too long), `key_in_lock` (Hale's key ring in Room 9's
  brass lock, tag "9"), `room9_dark` (Room 9 with the lamp dead, flashlight only; Hale's hard shadow on the wall),
  `clock_radio` (red LED "5:58" on Room 9's nightstand), `bath_door` (Room 9's bathroom door ajar on black),
  `under_desk` (hiding under the office desk: the door across the room, its long legs walking in, `inner=` to draw a
  face hanging upside-down), `office_window(dawn=)` (first light turning the blinds blue), `doorway(inside='room9dark')`.
  `horror.HALE_KEYS = False` draws Hale without the key ring on his belt (after ns05-b he dropped it outside Room 9).
  `vote_card(..., footer='... YOU DECIDE THE ENDING')` for the finale.
- ns07 (the endings) props/places (`engine/horror.py`): `exit_door` (the hallway's fire exit with push bar and red EXIT
  sign, swinging out onto the lot at sunrise), `motel_front(dawn=)` / `dawn_lot` (the Wren at sunrise, neon fading, Hale
  close with a long morning shadow), `under_bed` (POV under Room 9's bed: bathroom door on black, curtained window,
  the Visitor's legs at the bedside, `dawn=` a bar of sunrise across the carpet), `end_card` (THE END + red "FOLLOW FOR
  THE NEXT STORY" banner, no vote), `gas_station` (arc03 tease: FERNHILL GAS, canopy, two red pumps, kiosk, a car rolling
  in with its headlights off). Hale running away from camera: `characters.hale(view='back')`.
- New characters get a one-line visual description here.

## Arc03: Fernhill Gas (from 2026-12-05; arc02 at the Wren Motel is done)
- **Fernhill Gas:** a fictional 24-hour gas station alone on an empty two-lane highway at night: a flat white-lit
  canopy with a red fascia stripe over two pump islands with big number boards **1** (left) and **2** (right), red pumps,
  a small glass kiosk with the register, a green-on-black price sign "FERNHILL GAS / OPEN 24H" (`horror.gas_station`).
- **You (POV):** the new graveyard-shift clerk, alone in the kiosk. Navy sleeve (`reach_hand(kind='you')`).
- **Mae:** the owner, who wrote the rules and signs "- MAE". Not shown yet; when she is: a sturdy woman in her 60s,
  short white hair, red quilted vest over a plaid shirt, reading glasses on a chain. She arrives at 6 a.m.
- **The car:** a boxy dark sedan (`horror.car(head=0)`, headlights always OFF), driven by a too-tall thin silhouette with
  two pinpoint eye glints (`horror.car_driver`); when its dome light clicks on, the seat is empty.
- **The Visitor** followed you from the Wren ("See you tonight."): same face (`scare_face`), same long grey hands.
- **Mae's rules** (`horror.FERN_RULES`): 1. If a car pulls in with its headlights off, don't serve it. 2. Never turn off
  the canopy lights. 3. Don't look in the back seat. Signed "- MAE". **P.S. The last clerk served it.**
- fg01 shots (`engine/horror.py`): `forecourt` + `kiosk_frame` (looking out of the kiosk window: canopy, pumps 1/2,
  counter and register in the foreground), `note_focus(rows, hl_rows)` (any rules note on a counter), `pump_console`
  (intercom grille with a red TALK light, PUMP 1 READY / PUMP 2 LOCKED buttons; `buttons=False` for the intercom only),
  `fuel_gauge` (the car's dashboard, needle on F), `face_on_glass` (scare: face + long hands flat on the kiosk glass).
  Sounds: `screech` (tyres), `buzzer` (intercom), `click` (dome light / switch).
- **Dale:** the last clerk ("P.S. The last clerk served it."). Not shown; only his red FERNHILL GAS name tag
  "DALE · NIGHT CLERK" (fg02-a: pressed to the inside of the car's back window).
- fg02 shots (`engine/horror.py`): `pump_console(p2_ready=1)` (PUMP 2 READY in green), `pump_display` (pump 2's face:
  SALE $ spinning by itself, GALLONS 0.000, empty holster), `receipt` (thermal receipt printing; fg02-a "PAID: 1 CLERK"),
  `rear_window` (outside the car's rear side window: grey hand slapping from inside, breath fog, a word drawn in the fog,
  Dale's name tag), `back_seat_scare` (rear door flung open, its face lunging out), `breaker_panel` (CANOPY lever ON/OFF),
  `lights_out` (canopy dead, the Visitor walking toward the glass in the kiosk's spill), `FERN_BACK` (the back of Mae's
  note: "If the lights ever go out, it can come inside. The breaker is out back."), `kiosk_door` (glass door, OPEN sign,
  brass shop bell), `inside_scare` (its face beside you in the register's green glow). Sound: `bell` (shop door bell).
- Badge for arc03: "NEW STORY · EP n" on ep 1, then "EP n · YOU VOTED: X". TikTok/IG genre phrase: "Scary gas station
  story." YouTube titles: rule first, then "| Night Shift Rules: Fernhill Gas Ep n".

## Episode formula (horror + vote)
1. **0–0.5 s:** a moving, loud first frame: an impact, a knock, a light bursting, a glitch, with `sting` or `knock`.
2. **Hook text = the rule** ("RULE 2:" / "DON'T LOOK.") and the first VO line says the same rule.
3. **1–3 s:** a hard cut to a second reveal (the rule being broken, or the thing behind the door).
4. **Recap in one line for new viewers** inside the first 6 s ("Last night, you chose not to open the door.") plus the
   badge "EP n · YOU VOTED: B". This rewards voters and tells cold viewers what's going on.
5. 3–5 escalating beats, cut every ≤2 s until 8 s. At least 4 brand-new shots per episode.
6. **One jump scare** around 60–70% of the runtime (face, figure in the frame, light bursting) with `sting` + glitch +
   white flash, and a fake-out calm moment just before it.
7. **A planted clue** (a rule, a door number, a sound) that helps viewers choose. Pinned comment points at it.
8. **The vote card** for the last ~8 s: the question in white, two option cards "A | ..." (red) and "B | ..." (dark),
   "COMMENT A OR B · YOU DECIDE EP n+1". VO: "Comment A or B. The most votes decides episode n+1." Then a rewatch prompt
   tied to the clue, and a loop into frame 1. **Both options must be genuinely tempting**, and neither is "obviously right".
9. `script.json` → `choice {question, A, B}` must be filled; publish `pinned_comment` repeats the A/B options.
10. Description: hook sentence, "Night Shift Rules, Episode n. YOU decide what happens next.", the guardrail line,
   the A/B question, hashtags `#horror #scary #shorts` (+ `#creepy #nightshift #scarystories` in TikTok/IG captions).

## Branching (how votes become episodes)
Each run: count the votes on the last posted episode on **all three platforms** (YouTube + TikTok + Instagram, summed;
most votes wins; `tools/votes.py`), post the matching pre-built branch, then build **both** branches
of the next episode (`<slug>-a`, `<slug>-b`, e.g. `ns02-a-opened`, `ns02-b-stayed`). Each branch follows its choice
honestly: if viewers open the door, something really happens because they opened it. Choosing "safe" should never be
boring; it brings a different danger. Branches that lose are marked `skipped` in `log.json` (their videos are deleted
in housekeeping). Keep a running `canon` list in the arc entry of `log.json` (what has actually happened on screen).

## Retention rules (learned from the football arc, still apply)
ep001 on TikTok: 752 views, 7.4 s average watch of 31 s, 11% full watches; 74% gone by 5 s. **Almost all the loss is in the
first 5 seconds; viewers who reach 8 s stay.**
1. **Frame 1 moves** with an impact within 0.5 s and a hit sound. Never a static or abstract opener.
2. **Hook text and the first narration line say the same thing.**
3. **No slow bridge.** Cut at least every 2 s until 8 s; the 1–4 s stretch needs a second reveal or hard cut.
4. **End with a rewatch prompt tied to the planted detail.**
5. **Binary question** (A or B) in description, pinned comment and on screen. Open questions got 0 comments.
6. Measured gains from these rules on the football arc: IG skip rate 49% → 27%, IG avg watch 8.6 s → 19.5 s, TikTok
   full watches 11.5% → 19.7% → 23.6%, TikTok avg watch 7.5 s → 10.8 s → 16.7 s (ep001 → ep003).
7. **What did NOT improve (2026-11-28 analysis):** reach. TikTok views fell 757 → 701 → 614 even as retention rose;
   shares, saves and profile visits were ~0 on every post; ~1 new follower in total. Serialized "Part N" football
   stories didn't give cold viewers a reason to comment, share or follow. Horror + voting targets exactly these signals:
   votes = comments, "send this to the friend who'd open it" = shares, "your vote decides" = follows.
8. Re-check every run (Windsor `get_data`: instagram `media_views`, `media_reel_skip_rate`, `media_reel_avg_watch_time`,
   `media_comments_count`, `media_shares`, `media_saved`; tiktok_organic `video_views_count`,
   `video_average_time_watched`, `video_full_watched_rate`, `video_comments`, `video_shares`, `video_new_followers`,
   `video_view_retention_second` + `video_view_retention_percentage` (one row per second; filter by `video_id`); YouTube views/likes/comments from Buffer `get_post includeMetrics`) and record them in
   `log.json` → `analytics`. Track **comments (votes) and shares per 1k views** as the headline numbers for this lane.

## Growth rules (2026-11-29 analysis, Samir: "more views") — these override the formula above where they differ
Data: TikTok stalls at 620–760 views every time (first test batch, ~100% For You, 80–95% Sweden) because likes ~1%,
comments/shares/follows ~0. YouTube is biggest (1.2–1.8k per Short, 97% Shorts feed, US-led worldwide). Only 9–17% of
viewers reach 25 s, but every episode spent its last 8–9 s on the question card, so almost nobody saw the call to act.
9. **Length 24–28 s** (was 30–38). Cut setup lines; the vote card is **4–5 s max** and starts by ~21 s.
10. **Ask for the vote at the scare, not after it:** at the jump scare put a top caption "A OR B? COMMENT NOW" so the
    ~20% still watching see it at peak emotion; repeat it on the vote card.
11. **3-second hold target ≥ 60% on TikTok.** Frame 1 shows a face, figure or something moving toward camera, plus the
    rule as text. Never a prop/object (ep004's pen-on-contract: 36% at 3 s, 7.2 s avg watch; ep003's best hook: 61%).
12. **Make it sendable:** caption line "Send this to the friend who would open it 👀" (shares), and the pinned comment
    teases the next episode ("Ep 2 drops tomorrow. Follow so you don't miss what's behind the door.") (follows).
13. **Metadata:** YouTube title keyword-first ("Never Open the Door After 3 AM | Night Shift Rules Ep n #Shorts");
    TikTok/IG captions start with "A or B? 👇" then the hook; hashtags `#horror #scary #creepy #scarystories #horrortok`
    on TikTok (`#horrorstories` instead of `#horrortok` on IG). Cover frame = the scare face (`thumbnailOffset` /
    `thumb_offset` in ms) on TikTok and Instagram.
14. **Data 2026-11-29 (ns01, first horror ep):** YouTube 5 comments on 1.1k views in 8 h (4.4/1k, all earlier eps 0-0.7):
    the vote format works there. TikTok 3 s hold 39% (77% at 1 s, 52% at 2 s): the grey, small CCTV opener lost people.
    From ns02: frame 1 is the Visitor's face, big and lit, with a hit at 0.3 s; a hard cut by 1.3 s. Vote card helper:
    `horror.vote_card`; scare banner: `horror.ask_now`.
15b. **Data 2026-11-30 (ns01 vote, ~36 h):** 6 votes, all B (the cautious option): YouTube 5, TikTok 1, Instagram 0.
    YouTube is where votes come from (4.1 comments per 1k views); Instagram has given no real comments on any horror
    episode. Viewers pick "safe" when asked cold, so keep the safe option dangerous too, and keep a clue that argues
    for the risky one.
15. **Track it:** every run records TikTok retention at 1/3/5/8 s and comments + shares per 1k views per platform.
    If a rule here stops paying off, change it and note why.

## Growth format v2 (2026-11-30 analysis, Samir: "analyse why it's not getting more views and make it better")
Data: TikTok gives every video the same ~700-780-view first test batch (99% For You, 0% Follow/Search) and never pushes
further: 3 s hold 36-61% (ns01 39%), shares 0 on every post. YouTube 'engaged views' are only ~50% of views (half the
Shorts-feed viewers swipe within the first seconds); avg view 57-74% of length. Instagram skip rate 44-51% on recent Reels.
About 40% of each episode was a small CCTV monitor inside the frame (a tiny picture on a phone). Each episode opened on a
recap ("You didn't open the door", "EP 2 · YOU VOTED B"), which reads as "you missed something" to cold viewers. Only 7%
of TikTok viewers reached 25 s. These override earlier rules where they differ:
16. **Length 18-20 s.** One rule, one clue, one scare, the vote. Scare at ~11.5 s, vote card 13.6-18.4 s, 1 s clue
    rewatch, 0.5 s loop back into frame 1 (the same face), so replays count.
17. **Full-screen pictures.** Camera feeds fill the screen (`horror.CRT_FULL = True`; feed lifted `CRT_LIFT` px so its
    middle sits above the captions). No monitor-in-a-frame shots. Frames brighter: `horror.DARK_SCALE = 0.8`.
18. **Standalone hook.** Hook text and first VO line are the episode's rule, understandable with no earlier episodes
    ("NEVER SAY / YOUR NAME.", "HE HAS A KEY. / DON'T LET HIM IN."). The vote is rewarded by the small badge only; the
    consequence of the vote is shown, not narrated as a recap.
19. **Frame 1 = the face, full-screen, whole face visible** (zoom ~1.1, not an extreme close-up of the eyes), hit at 0.3 s.
20. **Instagram posts go out as Trial Reels** (`trial_params {graduation_strategy: "SS_PERFORMANCE"}`; Samir 2026-11-30):
    shown to non-followers first (the old followers came for football), shared with followers automatically if they
    perform. If Instagram refuses a trial for the account, post a normal Reel and note it.
21. **Searchable captions:** TikTok/IG captions name the genre in plain words after "A or B? 👇" (e.g. "scary motel
    story", "creepy night shift rules") because search and hashtag traffic are 0%.
22. First test of v2 = ns03 (posted 2026-12-01). Compare 3 s hold, avg watch %, full-watch rate and views against ns01/ns02.
23. **Data 2026-12-01 (ns02-b, 26 s, recap opener, ~24 h):** votes fell 6 -> 1 (YouTube 5 -> 0 comments on the same
    ~1.2k views; the only vote came from Instagram). TikTok 3 s hold 34% (ns01 39%), avg watch 5.4 s, 4% reach 25 s.
    Instagram improved (skip 37%, 13.2 s avg, 216 views, best horror Reel). This backs rule 18 (no recap openers).
    **Instagram Trial Reels are refused for this account** ("too few followers to create trial reels", 2026-12-01):
    keep trying `trial_params` each run (it becomes available with more followers) and fall back to a normal Reel.
24. **Data 2026-12-02 (ns03-b, first v2 episode, 20 s, face opener, ~24 h):** worse everywhere. YouTube 414 views
    (ns02-b 1.2k, every earlier Short 1.1-1.8k except ep004's prop opener at 224), TikTok 3 s hold 30% (39 -> 34 -> 30%
    over three face/recap openers), avg watch 4.4 s (22% of length, same share as before), IG skip 62% (ns02-b 37%).
    Votes 2, all TikTok. **Rule 19 changes:** frame 1 is no longer the face close-up (a big static face reads as
    "jump-scare bait" and gets swiped). From ns05: frame 1 = a figure in motion in a lit doorway (a door swinging open on
    someone at 0.3 s) with the rule as hook text; keep the face for the scare at 11.5 s. Compare ns05's 3 s hold and
    YouTube views against ns03-b/ns04-b. If YouTube stays low on 20 s cuts, test 26-28 s again (YouTube favoured them).
    Instagram Trial Reels still refused (2026-12-02).
25. **Data 2026-12-03 (ns04-b, 20 s, face opener + door shove at 0.9 s, ~24 h):** recovered everywhere on the same format:
    YouTube 896 views (ns03-b 414 at 24 h, 419 at 48 h), TikTok 3 s hold 36% (ns03-b 30%), 5 s 26% (17%), 8 s 19% (12%),
    avg 5.8 s, 39 likes (best yet), the lane's first TikTok share and follow; IG skip 48% (62%). Votes still tiny (1, TikTok).
    So 20 s is not what sank ns03-b; keep 20 s. ns05-b (posted 2026-12-03) is the first door-swinging opener: compare its
    3 s hold and YouTube views with ns04-b before changing anything else. Trial Reels still refused (2026-12-03).

26. **Data 2026-12-04 (ns05-b, 20 s, door swinging open on the Visitor at 0.3 s, ~24 h):** the figure-in-motion opener did
    not beat the face + shove opener. TikTok only 244 views at 24 h (every earlier TikTok got 720-810: it did not even get
    the usual first test batch), 3 s hold 32% (ns04-b 36%), 5 s 19% (26%), 8 s 13% (19%), avg 4.7 s; IG 103 views, skip
    54% (48%). **Zero votes on all three platforms** (first time); the finale went to the tie-break. YouTube views for
    ns05-b weren't readable yet (Buffer metrics stale, Windsor lag). Five episodes deep, each post reads as "part 5" to cold
    viewers and votes have shrunk 6 -> 1 -> 2 -> 1 -> 0. For arc03: make every episode a complete mini-story (rule, scare,
    twist) that a cold viewer can follow, keep the vote as a bonus, and make frame 1 the scariest *and* clearest image
    (big, lit, centred, moving toward camera). Trial Reels still refused (2026-12-04).

27. **Data 2026-12-05 (ns06-a finale, ~24 h; ns07-a ending posted today):** the serial kept sinking on TikTok and IG:
    ns06-a TikTok 263 views (second post in a row stuck at ~250, no 700-view test batch), 3 s hold 26% (lowest ever),
    5 s 16%, avg 4.0 s; IG 67 views, skip 60%. YouTube gave the only votes (2, both A, "a" and "pick a"); ns05-b reached
    629 YouTube views at ~26 h. **Arc02 ends; arc03 (Fernhill Gas) is built as standalone mini-stories:** every
    episode's hook is its own rule, no recap, a fresh place a cold viewer gets in 1 s. First test: fg01 (posting
    2026-12-06), frame 1 = a car rushing at the camera and stopping at the glass (big, lit, centred, moving toward camera,
    a figure inside). Compare its TikTok views (does it get the 700 batch back?), 3 s hold and YouTube views with ns04-b
    (36%, 896) and ns06-a (26%). votes.py now also reads "pick a", "I pick B", "choose A", "go B", "team A".
    Trial Reels still refused (2026-12-05).

28. **Data 2026-12-06 (ns07-a ending, ~24 h; fg01 posted today):** TikTok's third post in a row stuck at ~230-265 views
    (no 700 test batch) even though the 3 s hold rose 26% -> 30% and 8 s 9% -> 15% (avg 4.0 s): TikTok's reach looks
    capped at the account level, not only by the hook. YouTube 781 views at a ~3 h snapshot (ns06-a 934 at ~27 h). IG
    151 views, skip 48% (ns06-a 60%). Zero real comments and zero shares on all three platforms (ending had no vote).
    fg01 (standalone opener, car rushing at the camera) is the test: compare its TikTok views at 24 h with ~250 vs ~750.
    If fg01 also stalls at ~250 on TikTok, the next idea to try is posting TikTok at a different hour (Samir to decide)
    rather than changing the format again. Trial Reels still refused (2026-12-06).

## Guardrails (hard rules)
- Original characters and places only. No real people, real hotels/brands/chains, real crimes, real missing persons,
  or famous horror IP (no Slender-type, SCP, Backrooms or movie-monster lookalikes).
- Stories are fiction. Never claim "this really happened" or "true story".
- **Scary, not graphic (PG-13):** jump scares, dread, creepy faces and figures are fine. No blood, gore, wounds, bodies,
  violence shown on screen, self-harm or suicide themes, harm to children or animals, sexual content, slurs, or politics.
  The threat is implied (a hand on the handle, a shadow, a face at the lens).
- Every description includes the line "Fictional story. Animated, original characters."
- Music: only the generated sound bed. No copyrighted tracks.

## Arc structure
An arc is 5–7 voted episodes. Each episode stands alone (one rule, one scare, one choice) and moves the arc forward.
The finale's vote decides the ending. When an arc ends, the next run writes a **new arc** (new place, new rules list,
can keep the Visitor) and adds it to `series/log.json` with a premise, rules and a loose 5–7 episode plan (the votes
will bend it) before building episode 1.

---
## Archive: El Viejo (arc01, football, ep001–ep004)
El Viejo: 41-year-old keeper, charcoal #1 kit, salt-and-pepper beard with a white streak, "TEO" written on his wrist tape.
Teo: his son, early 20s, lime kit. The Director (ep004): long dark coat, short grey hair. Football guardrails: no real
players, clubs, crests, competitions or trophies. Arc ended early at ep004 by Samir's choice (2026-11-28).
