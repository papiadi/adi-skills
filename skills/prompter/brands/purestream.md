# PureStream — brand pack (AquaOne cat water fountain)

> Source of the product facts: the AquaOne owner's guide REV05 (Drive file `1hUvmk6TJlbwq2JeKikmLtKEvQGEg6XOB`) and the Handbook's "Product and offer" page in ClickUp. When they disagree with anything else, they win.

**Naming:** the first on-screen mention is "PureStream AquaOne", then "AquaOne".

**Product render Elements:** `@purestream-aquaone-front`, `@purestream-aquaone-sidefront`, `@purestream-aquaone-right`, `@purestream-aquaone-left`, `@purestream-aquaone-top`. Before keying a card to one, say which view it gives and pick the one that matches the angle. Older tags like `@purestream-angle-water-N` are stale.

**Geometry (reproduce exactly):**
- **Overall:** square in plan, wider than tall.
- **The housing:** TWO separate clear tanks of unequal size, the CLEAN WATER tank and the WASTE tank, that sit together in the body and lift out separately (owner's guide REV05). The bigger clean tank is at the BACK (under the head unit, holding the pump on its floor, under water) and the smaller waste tank is at the FRONT (under the tray's drain slot). Together they read as one clear block from outside. The clear front face is plain, with no vertical divider line; the divider shows only from the sides and three-quarters. A stepped notch is cut into one chamber's outer wall.
- **The collar:** a white collar wraps above the housing and carries the tray and head unit.
- **Head unit:** a low white block spanning the FULL WIDTH of the back edge, above and behind the tray. It has a glossy black top panel with three indicator icons in a row, STATUS and POWER at the right end. It's never a corner module.
- **Spout:** a small white scoop, part opaque and part clear, centred at the BACK EDGE of the tray, rising only slightly above the lip. Water arcs forward from it only during a refresh; between refreshes the tray holds clean, still water and the spout is dry. It's never a dome, never mid-tray, never faucet-sized.
- **Tray:** square, shallow stainless steel with a rolled lip, inset in the collar. A round sensor port sits near the front-left corner, and an oblong slot front-centre.
- The cat touches only the stainless tray and the clear part of the spout.
- **Flow is one-way:** clean chamber → tray → wastewater, never back. A cutaway that loops water back is the worst error.
- **Chambers:** clean at the back, used at the front. Describe what the camera sees, not the wall's orientation: a deep BACK tank (two thirds of the depth, 2.6 L) of clear light-blue water and a narrow FRONT tank (one third, 1.35 L) of cloudy grey-beige water, clearly contrasting, with the divider as a line on the side face. Never feed a side-view diagram (`b403-sealed-source`, a side cutaway) to a frame as a shape reference; models copy it as the front. The B403 brief's "fresh water on the left, used water on the right" describes its side-view diagram (`b403-sealed-source`, head unit on the left), not the front. Never write "left" and "right" chambers in a prompt, because models then draw the split on the front face (B403, 2026-11-24).
- No slime ever appears on the AquaOne.

**Mechanism (short):**
- **Traditional fountains:** one body of water shared by the reservoir, a submerged pump, a carbon filter and the bowl. Saliva, hair and crumbs re-enter the loop. The pink slime is Serratia marcescens, visible in 2–4 days.
- **AquaOne** (source: the owner's guide REV05, Drive file `1hUvmk6TJlbwq2JeKikmLtKEvQGEg6XOB`, and the Handbook's "Product and offer" page): two separate sealed tanks, 2.6 L clean and 1.35 L waste.
  - The pump sits on the floor of the clean tank, under water. Its sensor tells when the clean tank is empty.
  - Every 6, 9 or 12 hours (the owner picks), it drains the tray into the waste tank and refills it with fresh water from the clean tank. One press of the power button runs a refresh at any time.
  - Between refreshes the tray holds clean, still water. It is NOT a constant-stream fountain.
  - There is no filter and no sponge anywhere in the water path. (The sponges were the old ProCare cleaning kit, no longer sold.)
  - USB-C and a built-in battery that lasts weeks. Silent between refreshes, very quiet during one.
  - 250 × 200 × 170 mm (9.8 × 7.9 × 6.7 in), sits on the floor. The tray is 304 stainless steel.

**Claims:**
- The true claims, in the guide's own words: "no filters, no carbon, nothing to replace", "zero filters and nothing recycled", "your cat always drinks clean water, never yesterday's". The clean tank never touches used water.
- Never show or say the water flows all the time; it refreshes on a schedule and sits still between.
- Nothing built on "cats prefer running water". Defensible: "some cats are visually drawn to motion."
- No fountain causing hydration, better bloodwork or fewer UTIs. No "stainless is universally cleaner".
- Honesty is on-brand: pumps fail, some cats refuse fountains, you still refill and rinse.
- Per-batch claim rules in the brief win. Write only supported claims, and raise no compliance flags.

**Buyer:** a health-conscious owner, usually a woman 30–55+, already burned by a fountain (slime at day three, a dead pump at month three, filters every two weeks, a cat that drinks from the sink). She treats the cat as family, pays premium and distrusts marketing. Variants: the serial buyer with dead fountains, the faucet-cat owner, the senior-cat owner worried about kidneys, the walk-away back on bowls. The vet is the authority, not a salesperson.

**Arc and voice:**
- **Arc:** disgust → guilt → relief, never aspiration. Disgust is physical: slime on a finger, a smell, fur in cloudy water.
- **Voice:** "slimy", "scuzzy", "gross", "smelled like something died in it", "crystal clear", "peace of mind", "drinking like crazy". Never "revolutionary", "innovative", or a bare "fresh".
- **Set dressing:** the old fountain in pieces by the sink, vinegar, a drawer of cartridges, a running tap, a bottle brush, the fountain in an attic box.

**Recurring cast:**
- **Peanut:** a short-haired silver-grey mackerel tabby with dark stripes, dark leg rings, a black-tipped banded tail, a buff-cream belly, chest and muzzle, pale green eyes and a pink-brown nose, softly built. COAT LOCK against ginger and amber eyes.
- **Sakura:** a 27-year-old calico at a Japanese shelter.

**Drinking angles (always for AquaOne drinking shots):** the angle Elements `@p1-a-overheadfloor-drinking`, `@p2-b-highwide-drinking`, `@p3-c-sideblocked-drinking`, `@p4-d-groundlevel-drinking`, `@p5-e-sideward-drinking-png`, `@p6-f-tooclose-drinking`, `@p7-g-ownerpov-drinking`, `@p8-low-3-4-front-drinking`.
- Name one per card: "match its camera height and relationship exactly — use it for camera only, not its room, cat or objects."
- A batch of drinking shots uses a different angle on each card, picked at random when the editor doesn't name them.
- P6 shows only part of the unit, P7 hides the cat's face, and P2 is small in frame.

**Competitor Elements:** `@catit-flower-fountain`, `@petlibro-stainless`, `@prop_pet-libro-dockstream-2` (a different PetLibro unit), `@pawira-stainless`, `@mogobaba-top`, `@mogobaba-front`, `@common-fountain-filter-1`, `@common-fountain-filter-2`, `@dyson-v11`, plus the packaging `@aquabox`. Strip their branding in prompts.
