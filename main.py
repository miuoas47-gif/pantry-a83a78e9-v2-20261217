#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

Writes a printable HTML card deck and a Markdown twin to
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic: no clock,
no randomness, no network, sorted fixed data only.
"""
import html
import os

# Each card: (number, title, trigger, minutes, equipment, serves,
#             pull list [(item, grams)], timeline [(minute, step)],
#             swaps, fix, store)
CARDS = [
    ("01", "Crispy Leftover-Rice, Egg & Pea Skillet",
     "Cooked rice from yesterday and two eggs are all that is left.",
     12, "One wide pan + lid", "2",
     [("Cooked rice, cold and clumped", "300 g"), ("Eggs", "2 (100 g)"),
      ("Frozen peas or mixed veg", "120 g"), ("Onion or spring onion", "60 g"),
      ("Neutral oil", "15 ml (1 tbsp)"), ("Soy sauce", "15 ml (1 tbsp)"),
      ("Sugar or honey", "3 g (1/2 tsp)"), ("Chili flakes / hot sauce", "1 g"),
      ("Salt", "2 g, only if rice was unsalted")],
     [("0:00", "Break rice clumps apart with wet fingers; beat eggs with a pinch of salt."),
      ("1:00", "Pan on medium-high, oil in. Onion 2 min until edges colour."),
      ("3:00", "Rice in, spread flat, press once. Do not stir for 3 min — this is the crisp."),
      ("6:00", "Scatter peas, fold once, press flat again for 2 min."),
      ("8:00", "Push rice to the sides, eggs into the middle, scramble 45 seconds, fold through."),
      ("10:00", "Soy + sugar around the pan edge (it sizzles and caramelises), chili on top."),
      ("11:00", "Taste: flat means 2 ml more soy; harsh means 3 g sugar. Serve from the pan.")],
     "No peas: 100 g frozen corn, grated carrot, or chopped cabbage. No soy: 5 g salt + 5 ml vinegar. Brown rice works, add 2 min crisping.",
     "Soggy rice = pan was crowded or rice was warm. Rescue: spread thinner, raise heat, leave it alone 3 more minutes.",
     "Eat now. If kept: cool within 1 hour, fridge, reheat once until steaming throughout (rice is a repeat offender — never reheat twice)."),
    ("02", "Tuna, White Bean & Lemon Smash on Toast",
     "One tin of tuna, one tin of beans, bread going stale. No cooking at all.",
     8, "Bowl + fork + toaster (or dry pan)", "2",
     [("Tuna in oil or water, drained", "145 g tin (about 100 g drained)"),
      ("White beans / chickpeas, drained", "240 g (1 tin)"),
      ("Bread, thick slices", "4 slices (160 g)"),
      ("Lemon juice or vinegar", "15 ml (1 tbsp)"),
      ("Olive / neutral oil", "20 ml"), ("Red onion or shallot, fine", "30 g"),
      ("Salt", "3 g"), ("Black pepper", "1 g"),
      ("Chili flakes or mustard", "2 g")],
     [("0:00", "Beans into bowl, crush roughly with fork — half paste, half whole. This is the binder."),
      ("2:00", "Flake tuna in big pieces over the beans; do not mash it to dust."),
      ("3:00", "Onion, lemon, oil, salt, pepper, chili. Fold 6 times, no more."),
      ("5:00", "Toast bread hard — darker than breakfast. Rub with a cut garlic clove if you have one."),
      ("7:00", "Pile 150 g of smash per slice. Extra oil and pepper on top.")],
     "No tuna: second tin of beans + 5 g smoked paprika. No lemon: 10 ml vinegar + 2 g sugar. No bread: over 200 g cooked rice or in lettuce cups.",
     "Bland = needs acid first, salt second. Add 5 ml lemon, wait 60 seconds, taste again before salting.",
     "Smash keeps 2 days fridged; toast fresh each time. Do not store it already on bread."),
    ("03", "Peanut-Chili Noodle Rescue",
     "Dry noodles and the end of a peanut butter jar. Tastes like takeaway.",
     14, "One pot + mug", "2",
     [("Spaghetti, instant noodles or rice noodles", "160 g dry"),
      ("Peanut butter", "60 g (4 tbsp)"), ("Soy sauce", "30 ml (2 tbsp)"),
      ("Vinegar (rice, white or cider)", "15 ml"),
      ("Sugar / honey", "10 g"), ("Chili crisp, flakes or hot sauce", "5-10 g"),
      ("Garlic, grated (or 2 g powder)", "6 g"),
      ("Frozen veg or grated carrot", "150 g"),
      ("Hot noodle water", "120 ml, reserved")],
     [("0:00", "Salted water on. Sauce in mug: peanut butter, soy, vinegar, sugar, chili, garlic."),
      ("4:00", "Noodles in. Frozen veg in for the last 2 minutes of the packet time."),
      ("9:00", "Before draining, mug out 120 ml noodle water. Whisk 60 ml into sauce until glossy."),
      ("11:00", "Drain, return to hot pot off heat. Sauce over, toss with tongs 60 seconds."),
      ("13:00", "Too thick: splash water 15 ml at a time. Too salty: 5 g sugar + 5 ml vinegar.")],
     "No peanut butter: 50 g tahini, or 40 g any nut butter. Gluten-free: rice noodles, soak off heat 6 min. Add a fried egg (+50 g protein) if you have one.",
     "Sauce split and greasy = water was boiling when added. Whisk in 15 ml cold water and it comes back together.",
     "Best fresh. Leftovers: fridge 2 days, revive with 30 ml hot water and a hard toss."),
    ("04", "Red Lentil & Tomato-Paste Soup That Eats Like a Meal",
     "Dry lentils, a stock cube, the tomato paste tube. One pot, no chopping board heroics.",
     25, "One pot with lid", "3-4",
     [("Red lentils, rinsed", "200 g"), ("Onion, diced", "120 g"),
      ("Carrot or potato, small dice", "120 g"),
      ("Tomato paste", "45 g (3 tbsp)"), ("Oil", "20 ml"),
      ("Stock cube + water", "1 cube + 900 ml"),
      ("Cumin or curry powder", "4 g (2 tsp)"),
      ("Salt", "4 g, adjust at end"), ("Lemon juice / vinegar", "10 ml"),
      ("Yoghurt or oil to finish (optional)", "30 g")],
     [("0:00", "Oil, onion, carrot, pinch of salt, medium heat 5 min."),
      ("5:00", "Tomato paste + spice, fry 2 min until brick-red and sweet-smelling."),
      ("7:00", "Lentils + stock in. Boil, then low simmer, lid ajar."),
      ("20:00", "Lentils should have collapsed. Whisk hard 20 seconds for a creamy body."),
      ("22:00", "Salt, lemon. Rest 3 min off heat — it thickens as it stands."),
      ("25:00", "Bowl, swirl of yoghurt or oil, chili if wanted. Bread for dunking.")],
     "Green/brown lentils: +15 min and they stay whole — fine, call it rustic. No tomato paste: 400 g tinned tomato, reduce water to 600 ml.",
     "Thin soup: simmer uncovered 5 min. Too thick next day: 100 ml water per bowl, re-salt.",
     "Fridge 4 days, freezes 3 months in 300 g portions. Thickens overnight — that is normal."),
    ("05", "Potato, Onion & Sardine Hash",
     "Two potatoes, an onion, a tin of sardines nobody wanted. Crispy, salty, filling.",
     20, "One heavy pan", "2",
     [("Potatoes, 1.5 cm cubes, skin on", "450 g"),
      ("Onion, sliced", "120 g"),
      ("Sardines in oil, drained (keep oil)", "125 g tin"),
      ("Sardine oil + neutral oil", "25 ml total"),
      ("Smoked paprika or chili", "3 g"), ("Salt", "3 g"),
      ("Vinegar or lemon", "10 ml"), ("Egg (optional, on top)", "1-2")],
     [("0:00", "Potato cubes into cold salted water, boil 6 min. Drain, steam-dry 2 min in the colander."),
      ("8:00", "Pan medium-high, oils in. Potatoes in one layer, undisturbed 5 min."),
      ("13:00", "Turn once, onion in, 4 min. Paprika in the last minute."),
      ("17:00", "Sardines laid on top in big pieces, 2 min to heat through. Do not stir them to mush."),
      ("19:00", "Vinegar over, salt check. Fried egg on top if using.")],
     "No sardines: 145 g tuna, or 200 g chickpeas crisped the same way. Sweet potato: skip the boil, fry 12 min.",
     "Potatoes sticking = moved too early. Leave them; they release when the crust forms. A splash of water + lid for 60 seconds frees a stubborn pan.",
     "Hash reheats well in a dry pan 5 min. Fridge 2 days."),
    ("06", "Chickpea & Tomato Stew, Cumin-First",
     "Two tins and a spice jar. The stew that makes plain rice taste planned.",
     18, "One pot or deep pan", "2-3",
     [("Chickpeas, drained (keep 100 ml liquid)", "480 g (2 tins)"),
      ("Tinned tomatoes", "400 g"), ("Onion, diced", "100 g"),
      ("Garlic", "8 g"), ("Oil", "25 ml"),
      ("Cumin, ground", "5 g (2.5 tsp)"),
      ("Smoked paprika", "3 g"), ("Sugar", "4 g"),
      ("Salt", "4 g"), ("Cooked rice or bread, to serve", "300 g / 4 slices")],
     [("0:00", "Onion in oil, medium, 5 min until soft and sweet."),
      ("5:00", "Garlic, cumin, paprika 60 seconds — fragrant, not brown."),
      ("6:00", "Tomatoes, sugar, salt. Simmer 5 min, crush tomatoes with the spoon."),
      ("11:00", "Chickpeas + 100 ml tin liquid. Simmer 6 min. Crush 1/4 of them against the pot side to thicken."),
      ("17:00", "Taste: acid sharp = 2 g more sugar. Serve over rice with oil on top.")],
     "Any bean works. Add 150 g frozen spinach at minute 14. Coconut milk (200 ml) instead of tin liquid = richer, reduce salt to 3 g.",
     "Watery: crush more chickpeas, simmer uncovered. Bitter spice: it scorched — add 5 g sugar and 10 ml vinegar to pull it back.",
     "Better tomorrow. Fridge 4 days, freeze 3 months."),
    ("07", "Savoury Oat Congee Bowl with Egg & Soy",
     "Oats are not just breakfast. Cooked loose with stock they become congee in 8 minutes.",
     10, "Small pot", "1-2",
     [("Rolled oats", "80 g"), ("Water or stock", "600 ml"),
      ("Egg", "1 (50 g)"), ("Soy sauce", "10 ml"),
      ("Sesame or neutral oil", "5 ml"),
      ("Ginger, grated (or 1 g powder)", "5 g"),
      ("Spring onion / frozen peas", "40 g"),
      ("White pepper or chili", "1 g"), ("Salt", "2 g if water, 0 if stock")],
     [("0:00", "Oats + liquid + ginger, bring to a simmer, stir."),
      ("3:00", "Low heat, stir every minute. Oats swell and turn silky."),
      ("7:00", "Peas in. Egg beaten, drizzled in a thin stream while stirring — egg ribbons."),
      ("9:00", "Off heat: soy, oil, pepper. Rest 1 min. It should pour like thick soup.")],
     "Steel-cut oats: 25 min, +200 ml water. Add 60 g leftover chicken or tofu cubes at minute 5. Sweet version: skip soy/egg, add 15 g sugar + cinnamon.",
     "Gluey = too little liquid or boiled hard. Whisk in 100 ml hot water; next time keep it at a bare simmer.",
     "Eat fresh; it sets solid in the fridge. Revive with 150 ml water and a whisk over heat."),
    ("08", "Stale-Bread Pizza Melts",
     "Bread ends, tomato paste, cheese scraps, frozen corn. Friday-night energy, Tuesday pantry.",
     12, "Oven 220C or lidded pan", "2",
     [("Stale bread / tortillas / pitta", "4 pieces (160 g)"),
      ("Tomato paste", "40 g"), ("Water", "30 ml"),
      ("Oil", "10 ml"), ("Dried oregano / mixed herbs", "2 g"),
      ("Cheese, any ends grated", "100 g"),
      ("Frozen corn / peas / onion", "80 g"),
      ("Salt", "2 g"), ("Chili flakes", "1 g")],
     [("0:00", "Oven on. Sauce: paste + water + oil + herbs + salt, whisked smooth."),
      ("3:00", "Bread on tray, sauce edge to edge (dry edges burn), cheese, veg, chili."),
      ("5:00", "Bake 7 min until cheese bubbles and edges crisp. Pan version: lid on, low, 6 min."),
      ("12:00", "Rest 2 min — molten cheese burns. Cut, eat.")],
     "No cheese: 80 g hummus spread after baking + chili oil. No tomato paste: 100 g tinned tomato simmered 5 min to thicken.",
     "Soggy base: toast bread 2 min before saucing next time; tonight, finish 2 min directly on the oven rack.",
     "Assemble fresh. Sauce keeps 5 days fridged in a jar."),
    ("09", "Black Bean & Corn Soup, Lime at the End",
     "Two tins, one onion, a stock cube. Smoky, thick, zero fresh shopping.",
     20, "One pot", "3",
     [("Black beans, drained", "480 g (2 tins)"),
      ("Sweetcorn, tinned or frozen", "200 g"),
      ("Onion, diced", "100 g"), ("Garlic", "6 g"),
      ("Oil", "20 ml"), ("Smoked paprika", "4 g"),
      ("Cumin", "3 g"), ("Stock cube + water", "1 + 700 ml"),
      ("Salt", "4 g"), ("Lime juice or vinegar", "15 ml")],
     [("0:00", "Onion in oil 5 min. Garlic + spices 60 seconds."),
      ("6:00", "Beans, corn, stock. Simmer 10 min."),
      ("16:00", "Blend or mash 1/3 of the pot, stir back — body without cream."),
      ("18:00", "Salt, then lime off the heat. Acid last keeps it bright.")],
     "Kidney beans or chickpeas swap 1:1. Add 100 g rice at minute 6 for a one-pot meal (+200 ml water).",
     "Flat after lime = needs salt, not more lime. Add 1 g at a time.",
     "Fridge 4 days, freeze 3 months. Corn stays sweet; beans soften — fine."),
    ("10", "Aglio e Olio with Frozen Veg & Stale-Bread Crumbs",
     "Spaghetti, garlic, oil, chili — plus the crumbs that make it feel finished.",
     16, "Pot + pan", "2",
     [("Spaghetti / linguine", "180 g dry"),
      ("Garlic, sliced thin", "15 g (4 cloves)"),
      ("Olive / neutral oil", "45 ml"),
      ("Chili flakes", "2 g"),
      ("Frozen peas / broccoli", "150 g"),
      ("Stale bread crumbs", "40 g"),
      ("Salt", "10 g for pasta water + 2 g"),
      ("Lemon juice / vinegar", "10 ml"),
      ("Pasta water, reserved", "150 ml")],
     [("0:00", "Pasta water on, salted like the sea (10 g per litre)."),
      ("5:00", "Crumbs in 10 ml oil, medium, 3 min to golden. Out, salted, aside."),
      ("8:00", "Pasta in. Garlic + chili in remaining oil on LOW — pale gold, never brown."),
      ("14:00", "Veg into pasta pot last 2 min. Reserve 150 ml water, drain."),
      ("15:00", "Pasta into garlic oil + 80 ml water, toss hard 60 seconds until glossy. Lemon, crumbs on top.")],
     "No fresh garlic: 3 g powder added with pasta, not fried. Butter (30 g) instead of half the oil = richer.",
     "Burnt garlic is bitter forever — if it browns, restart the oil. It costs 3 minutes and saves the dish.",
     "Eat immediately; oil sauces do not wait. Crumbs keep a week in a jar."),
    ("11", "Wilting-Veg & Fried Egg Rice Bowl",
     "Whatever is dying in the crisper, cooked hard and fast, egg on top, sauce over all.",
     15, "One pan / wok", "2",
     [("Cooked rice or 140 g dry", "300 g cooked"),
      ("Wilting veg (cabbage, carrot, courgette, greens)", "300 g, cut bite-size"),
      ("Eggs", "2"), ("Oil", "25 ml"),
      ("Soy sauce", "20 ml"), ("Sugar", "5 g"),
      ("Vinegar", "10 ml"), ("Garlic or ginger", "8 g"),
      ("Chili / pepper", "2 g")],
     [("0:00", "Sauce mixed: soy, sugar, vinegar. Veg sorted: hard (carrot, cabbage stem) vs soft (leaves)."),
      ("2:00", "Pan ripping hot, 15 ml oil. Hard veg 3 min, soft veg 2 min. Char is flavour."),
      ("7:00", "Garlic/ginger 30 seconds. Sauce in, toss 60 seconds until it coats and shines."),
      ("9:00", "Veg over rice. Same pan, remaining oil, eggs fried with lacy edges, 2-3 min."),
      ("13:00", "Egg on top, chili over. Break the yolk into the rice — that is the second sauce.")],
     "No rice: noodles, toast, or a tortilla wrap. No egg: 150 g tofu or chickpeas crisped first.",
     "Veg steamed grey instead of charred = pan crowded. Cook in two batches; it is faster in the end.",
     "Veg + rice fridge 2 days; fry the egg fresh. Always."),
    ("12", "Cocoa Oat Mug Cake (The Sweet Rescue)",
     "Midnight needs dessert too. Five pantry items, one mug, ninety seconds.",
     6, "Mug + microwave (or small pan)", "1",
     [("Rolled oats, blended or fine", "40 g"),
      ("Cocoa powder", "10 g (2 tbsp)"),
      ("Sugar", "25 g"), ("Baking powder", "2 g (1/2 tsp)"),
      ("Milk or water", "60 ml"), ("Oil or melted butter", "15 ml"),
      ("Salt", "1 pinch"), ("Peanut butter centre (optional)", "15 g")],
     [("0:00", "Dry things in mug, whisk with fork. Wet things in, whisk to a thick batter."),
      ("2:00", "Rest 2 min — oats drink the liquid. Peanut butter pushed into the centre if using."),
      ("4:00", "Microwave 90 seconds at full power. Top should look just set, centre soft."),
      ("6:00", "Rest 1 min (it finishes cooking). Eat from the mug, no washing-up guilt.")],
     "No cocoa: cinnamon 2 g + extra 5 g sugar. No microwave: batter into oiled pan, lid on, lowest heat 8 min.",
     "Rubbery = overcooked by 20 seconds. Next time stop when the centre still looks slightly wet.",
     "One mug, one sitting. Batter does not keep."),
]

TRIAGE = [
    ("1. What dies first?", "Wilting greens, cooked rice, opened tins, bread ends, ripe banana. Cook the dying thing; the tins can wait a year."),
    ("2. Pick the base", "Rice, noodles, oats, bread, potato, or beans. One base, generously portioned (75-90 g dry carb per person), beats three small sides."),
    ("3. Add protein", "Egg (50 g), tin of fish (100 g drained), beans/lentils (120-240 g), peanut butter (30 g). Aim 15-25 g protein per plate or you will be hungry again at 2 a.m."),
    ("4. Fat + acid + salt", "15-25 ml oil for richness, 10-15 ml lemon/vinegar for brightness, salt in layers. Missing one of the three is why pantry food tastes like punishment."),
    ("5. One loud flavour", "Chili, smoked paprika, cumin, garlic, soy, mustard, curry powder. Pick ONE and use enough of it (3-5 g spice, not a dusting)."),
    ("6. Crunch or freshness", "Toasted crumbs, raw onion, frozen peas barely warmed, a fried egg's lacy edge. Texture contrast is the difference between rescue and ration."),
]

BOOSTERS = [
    ("Soy-ginger", "15 ml soy + 5 g sugar + 5 g grated ginger + 5 ml vinegar", "Rice, eggs, wilting veg (Cards 01, 11)"),
    ("Peanut-chili", "60 g peanut butter + 30 ml soy + 15 ml vinegar + 10 g sugar + 5 g chili + 60 ml hot water", "Noodles, cabbage slaw (Card 03)"),
    ("Smoky paprika oil", "30 ml oil warmed + 4 g smoked paprika + 2 g salt, off heat", "Beans, potato, eggs (Cards 05, 09)"),
    ("Lemon-mustard", "15 ml lemon + 10 g mustard + 20 ml oil + 3 g honey/sugar", "Tuna, beans, potato salad (Card 02)"),
    ("Tomato-herb", "40 g tomato paste + 30 ml water + 10 ml oil + 2 g oregano + 2 g salt", "Bread melts, pasta, chickpeas (Cards 06, 08)"),
    ("Sweet-heat glaze", "20 g sugar + 15 ml vinegar + 5 g chili + 2 g salt, simmered 2 min", "Fried egg, tofu, leftover chicken"),
]

INDEX = [
    ("Cooked rice, leftover", "01, 11"), ("Eggs", "01, 07, 11"),
    ("Tinned tuna / sardines", "02, 05"), ("Beans & chickpeas (tinned)", "02, 06, 09"),
    ("Dry noodles / spaghetti", "03, 10"), ("Peanut butter", "03, 12"),
    ("Red lentils", "04"), ("Potatoes", "05"), ("Oats", "07, 12"),
    ("Stale bread", "02, 08, 10"), ("Frozen veg", "01, 03, 08, 10"),
    ("Wilting fresh veg", "11"), ("Tomato paste / tinned tomato", "04, 06, 08"),
    ("Cocoa", "12"), ("Nothing but tins", "02, 06, 09"),
    ("No cooking possible", "02"), ("Sweet tooth, midnight", "12"),
]

SAFETY = [
    "Smell is a clue, not a verdict. Mould on bread, soft cheese or cooked food = whole item out, not the spot cut off.",
    "Cooked rice: cool within 1 hour, fridge, eat within 1 day, reheat once until steaming. Rice left out overnight is bin food, however fine it smells.",
    "Opened tins: decant to a container, fridge, use in 2 days. Never store food in the opened tin.",
    "Eggs past date: crack into a cup first; a good egg smells of nothing. Floating in water means old, not automatically unsafe — the sniff decides.",
    "Frozen veg with heavy ice crystals and freezer burn is a quality problem, not a safety one. Cook it hard (Cards 01, 10) and add acid.",
    "When in doubt with meat, fish or cooked leftovers: throw it out. A rescue meal is not worth a 3 a.m. emergency.",
]

# num -> (tags, approx protein per serving)
TAGS = {
    "01": ("vegetarian · one pan · gluten-free if tamari", "~14 g"),
    "02": ("no-cook · pescatarian", "~22 g"),
    "03": ("vegan · one pot", "~16 g"),
    "04": ("vegan · one pot · freezer-friendly", "~13 g"),
    "05": ("pescatarian · one pan · gluten-free", "~18 g"),
    "06": ("vegan · one pot · freezer-friendly", "~15 g"),
    "07": ("vegetarian · one pot · 10 minutes", "~12 g"),
    "08": ("vegetarian · oven or lidded pan", "~13 g"),
    "09": ("vegan · one pot · gluten-free · freezer-friendly", "~14 g"),
    "10": ("vegan option · two pans", "~12 g"),
    "11": ("vegetarian · one pan · uses wilting veg", "~15 g"),
    "12": ("vegetarian · microwave · dessert", "~7 g"),
}

FINDER = [
    ("Only 5-10 minutes", "02 (no-cook smash), 07 (oat congee), 12 (mug cake)"),
    ("No cooking possible", "02 — toast optional, smash works on crackers or rice"),
    ("One pan only", "01, 05, 11 (08 in a lidded pan)"),
    ("One pot only", "03, 04, 06, 07, 09"),
    ("Feed 3-4 people", "04, 06, 09 — or double 01/03 in the widest pan you own"),
    ("Vegan tonight", "03, 04, 06, 09, 10 (skip cheese/butter swaps)"),
    ("Gluten-free tonight", "01 (tamari), 04, 05, 06, 07, 09, 11, 12"),
    ("Something is wilting", "11 first, then 01 or 10 for frozen veg"),
    ("Dessert, obviously", "12"),
]

SCALING = [
    ("Cooking for one", "Halve everything except oil and spice: use 2/3 of both, because a small pan still needs coating and seasoning does not scale linearly. Cards 07 and 12 are already single-portion."),
    ("Cooking for four", "Double the base and protein, but only 1.5x the salt, chili and acid; taste and climb. Cook rice/noodle cards in two batches — a crowded pan steams instead of crisping (see Card 01 fix)."),
    ("Salt ladder", "Under-salted tastes flat, not 'healthy'. Add 1 g, stir, wait 60 seconds, taste again. Acid (5 ml lemon/vinegar) often fixes 'flat' before salt does."),
    ("Heat ladder", "Chili blooms in fat: add half early, half at the table. Overshot? Sugar 3 g + acid 5 ml + a spoon of yoghurt or peanut butter pulls it back."),
    ("Water ladder", "Soups and sauces thicken as they stand. Judge consistency after a 2-minute rest, then loosen 15-30 ml at a time. You can always add water; you cannot take it out."),
]

CSS = """
:root{--ink:#1d2433;--paper:#fffaf0;--accent:#b34700;--accent2:#14532d;--line:#e5d9c3}
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;color:var(--ink);background:#141a2e}
.wrap{max-width:880px;margin:0 auto;padding:32px 18px 64px}
.cover{background:linear-gradient(160deg,#1b2340,#2b1a3e);color:#fdf6e3;border-radius:18px;padding:44px 38px;margin-bottom:22px}
.cover h1{font-size:42px;line-height:1.05;margin:0 0 12px}
.cover p{font-size:17px;line-height:1.55;max-width:640px}
.kicker{letter-spacing:.22em;text-transform:uppercase;font-size:12px;color:#f2c879;font-family:Helvetica,Arial,sans-serif}
section,.card{background:var(--paper);border-radius:14px;padding:26px 30px;margin-bottom:18px;border:1px solid var(--line)}
h2{font-size:26px;margin:0 0 12px}h3{font-family:Helvetica,Arial,sans-serif;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:20px 0 8px}
p,li{line-height:1.55;font-size:15.5px}
table{width:100%;border-collapse:collapse;font-size:14.5px}
td,th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
.meta{font-family:Helvetica,Arial,sans-serif;font-size:13px;color:#5b5340}
.trigger{font-style:italic;color:#4a4232}
.num{font-family:Helvetica,Arial,sans-serif;font-weight:bold;color:var(--accent);font-size:14px;letter-spacing:.2em}
.cols{display:grid;grid-template-columns:1fr 1.4fr;gap:26px}
@media(max-width:640px){.cols{grid-template-columns:1fr}.cover h1{font-size:32px}}
@media print{body{background:#fff}.wrap{padding:0}.card,section{break-inside:avoid;border:none}.cover{border-radius:0}}
"""


def esc(s):
    return html.escape(str(s), quote=True)


def render_html():
    out = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
           "<title>Midnight Pantry Rescue Recipe Cards</title>",
           f"<style>{CSS}</style></head><body><div class=\"wrap\">"]
    out.append('<header class="cover"><p class="kicker">Shops closed · Fridge nearly empty · Still eating well</p>'
               "<h1>Midnight Pantry Rescue Recipe Cards</h1>"
               "<p>Twelve gram-level cards for the exact moment the shops are shut and the pantry "
               "looks like a dare. Every card names its rescue trigger, a minute-by-minute timeline, "
               "substitutions for the thing you do not have, and the fix for the way it usually goes wrong. "
               "Plus a 60-second triage, six flavour boosters, and the safety rules that keep a rescue "
               "from becoming a regret.</p></header>")
    out.append("<section><h2>The 60-Second Pantry Triage</h2>"
               "<p>Before choosing a card, run this once. It turns a random shelf into a meal plan.</p><table>")
    for a, b in TRIAGE:
        out.append(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>")
    out.append("</table></section>")
    out.append("<section><h2>All Twelve Cards at a Glance</h2><table>"
               "<tr><th>#</th><th>Card</th><th>Time</th><th>Serves</th><th>Tags</th><th>Protein/serving</th></tr>")
    for num, title, trigger, mins, equip, serves, pull, timeline, swaps, fix, store in CARDS:
        tags, protein = TAGS[num]
        out.append(f"<tr><td>{num}</td><td>{esc(title)}</td><td>{mins} min</td>"
                   f"<td>{esc(serves)}</td><td>{esc(tags)}</td><td>{esc(protein)}</td></tr>")
    out.append("</table></section>")
    out.append("<section><h2>Find Your Card by Your Situation</h2><table>")
    for a, b in FINDER:
        out.append(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>")
    out.append("</table></section>")
    out.append("<section><h2>Find Your Card by What You Have</h2><table>")
    for a, b in INDEX:
        out.append(f"<tr><td>{esc(a)}</td><td>Card {esc(b)}</td></tr>")
    out.append("</table></section>")
    for num, title, trigger, mins, equip, serves, pull, timeline, swaps, fix, store in CARDS:
        out.append(f'<article class="card"><p class="num">CARD {num}</p><h2>{esc(title)}</h2>')
        out.append(f'<p class="trigger">{esc(trigger)}</p>')
        tags, protein = TAGS[num]
        out.append(f'<p class="meta">{mins} minutes · Serves {esc(serves)} · {esc(equip)} · '
                   f'{esc(tags)} · Protein {esc(protein)}/serving</p>')
        out.append('<div class="cols"><div><h3>Pull from the pantry</h3><table>')
        for item, qty in pull:
            out.append(f"<tr><td>{esc(item)}</td><td>{esc(qty)}</td></tr>")
        out.append("</table></div><div><h3>Minute by minute</h3><table>")
        for t, step in timeline:
            out.append(f"<tr><th>{esc(t)}</th><td>{esc(step)}</td></tr>")
        out.append("</table></div></div>")
        out.append(f"<h3>If you are missing something</h3><p>{esc(swaps)}</p>")
        out.append(f"<h3>Fix it</h3><p>{esc(fix)}</p>")
        out.append(f"<h3>Leftovers</h3><p>{esc(store)}</p></article>")
    out.append("<section><h2>Six Flavour Boosters (Ratios, Not Vibes)</h2><table>"
               "<tr><th>Booster</th><th>Ratio</th><th>Use on</th></tr>")
    for a, b, c in BOOSTERS:
        out.append(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>")
    out.append("</table></section>")
    out.append("<section><h2>Scaling &amp; Seasoning Ladders</h2><table>")
    for a, b in SCALING:
        out.append(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>")
    out.append("</table></section>")
    out.append("<section><h2>Rescue Safety Rules</h2><ul>")
    for s in SAFETY:
        out.append(f"<li>{esc(s)}</li>")
    out.append("</ul></section>")
    out.append("<section><h2>Restock List (So Next Midnight Is Easy)</h2>"
               "<p>Keep these and every card in this deck is always within reach: rice, spaghetti, oats, "
               "red lentils (200 g), tinned beans x2, tinned tomatoes, tuna, sardines, tomato paste, "
               "peanut butter, soy sauce, vinegar, oil, sugar, salt, chili flakes, cumin, smoked paprika, "
               "stock cubes, frozen peas, eggs, onions, potatoes, bread in the freezer.</p></section>")
    out.append("</div></body></html>")
    return "\n".join(out) + "\n"


def render_md():
    out = ["# Midnight Pantry Rescue Recipe Cards", "",
           "Twelve gram-level cards for when the shops are shut and the pantry looks like a dare. "
           "Each card: rescue trigger, minute-by-minute timeline, substitutions, failure fix, leftovers.", "",
           "## The 60-Second Pantry Triage", ""]
    for a, b in TRIAGE:
        out.append(f"- **{a}** {b}")
    out += ["", "## All Twelve Cards at a Glance", "",
            "| # | Card | Time | Serves | Tags | Protein/serving |",
            "|---|---|---|---|---|---|"]
    for num, title, trigger, mins, equip, serves, pull, timeline, swaps, fix, store in CARDS:
        tags, protein = TAGS[num]
        out.append(f"| {num} | {title} | {mins} min | {serves} | {tags} | {protein} |")
    out += ["", "## Find Your Card by Your Situation", ""]
    for a, b in FINDER:
        out.append(f"- **{a}:** {b}")
    out += ["", "## Find Your Card by What You Have", ""]
    for a, b in INDEX:
        out.append(f"- {a}: Card {b}")
    for num, title, trigger, mins, equip, serves, pull, timeline, swaps, fix, store in CARDS:
        out += ["", f"## Card {num} — {title}", "", f"*{trigger}*", "",
                f"{mins} minutes · Serves {serves} · {equip} · {TAGS[num][0]} · "
                f"Protein {TAGS[num][1]}/serving", "", "### Pull from the pantry", ""]
        for item, qty in pull:
            out.append(f"- {item}: {qty}")
        out += ["", "### Minute by minute", ""]
        for t, step in timeline:
            out.append(f"- **{t}** {step}")
        out += ["", f"**If you are missing something:** {swaps}", "",
                f"**Fix it:** {fix}", "", f"**Leftovers:** {store}"]
    out += ["", "## Six Flavour Boosters (Ratios, Not Vibes)", ""]
    for a, b, c in BOOSTERS:
        out.append(f"- **{a}:** {b} — use on {c}")
    out += ["", "## Scaling & Seasoning Ladders", ""]
    for a, b in SCALING:
        out.append(f"- **{a}:** {b}")
    out += ["", "## Rescue Safety Rules", ""]
    for s in SAFETY:
        out.append(f"- {s}")
    out += ["", "## Restock List (So Next Midnight Is Easy)", "",
            "Rice, spaghetti, oats, red lentils, tinned beans x2, tinned tomatoes, tuna, sardines, "
            "tomato paste, peanut butter, soy sauce, vinegar, oil, sugar, salt, chili flakes, cumin, "
            "smoked paprika, stock cubes, frozen peas, eggs, onions, potatoes, bread in the freezer.", ""]
    return "\n".join(out)


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    for name, text in (("index.html", render_html()),
                       ("midnight-pantry-rescue-cards.md", render_md())):
        path = os.path.join(outdir, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.chmod(path, 0o644)
    print("wrote index.html and midnight-pantry-rescue-cards.md")


if __name__ == "__main__":
    main()
