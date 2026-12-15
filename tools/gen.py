import json, os, html
APP={'refrigerator-repair': 'Refrigerator', 'washer-repair': 'Washer', 'dryer-repair': 'Dryer', 'dishwasher-repair': 'Dishwasher', 'oven-range-repair': 'Oven / Range', 'microwave-repair': 'Microwave'}
ROOT = '.'
SITE = 'https://pittsburgh-appliancefix.com'
import hashlib
JSV = hashlib.md5(open('assets/booking.js','rb').read()).hexdigest()[:8]
CSSV = hashlib.md5(open('assets/site.css','rb').read()).hexdigest()[:8]
PHONE = '(412) 467-0624'
TEL = '+14124670624'
HOURS = 'Open 24/7, including weekends'

SERVICES = [
 dict(slug='refrigerator-repair', name='Refrigerator Repair', short='Refrigerator',
  intro='A refrigerator that stops cooling can spoil a week of groceries overnight. Our technicians repair top-freezer, bottom-freezer, side-by-side, French-door and built-in refrigerators across Greater Pittsburgh, usually on the first visit.',
  problems=[('Refrigerator not cooling','Often a failed evaporator or condenser fan, a dirty condenser coil, a defrost problem or a start relay. We test each part before replacing anything.'),
            ('Freezer working, fridge warm','Usually a defrost system failure (heater, thermostat or control board) that lets ice block airflow from the freezer.'),
            ('Ice maker not making ice','Frozen fill tube, failed water inlet valve, clogged filter or a bad ice maker module.'),
            ('Water leaking on the floor','Clogged defrost drain, cracked drain pan or a loose water line behind the unit.'),
            ('Loud buzzing or clicking','Worn fan motor, ice on the fan blade, or a compressor relay struggling to start.'),
            ('Frost build-up','Torn door gasket or a defrost component that has stopped working.')],
  tips=['Vacuum the condenser coils once or twice a year.','Keep at least an inch of space behind the unit for airflow.','Replace the water filter every 6 months.','Check door gaskets with a dollar bill: if it slides out easily, the seal is weak.'],
  faq=[('Is it worth repairing a 10-year-old refrigerator?','Usually yes when the problem is a fan, relay, thermostat, defrost part or ice maker. Sealed-system repairs (compressor or refrigerant leaks) cost more, and our technician will tell you honestly if replacement makes more sense.'),
       ('How long does food last if my fridge stops cooling?','About 4 hours with the doors closed, according to USDA food safety guidance. A full freezer holds about 48 hours. Call early so we can schedule you the same day.'),
       ('Do you repair built-in refrigerators?','Yes. We service built-in and counter-depth models including Sub-Zero, KitchenAid, GE Monogram, Viking and Bosch.')]),
 dict(slug='washer-repair', name='Washer Repair', short='Washer',
  intro='We repair top-load, front-load and high-efficiency washing machines in homes across Greater Pittsburgh. Most washer repairs are finished in one visit with parts our technicians carry on the van.',
  problems=[('Washer won\'t drain','Clogged drain pump filter, a sock in the pump, a kinked drain hose or a failed pump motor.'),
            ('Won\'t spin or agitate','Broken lid switch or door lock, worn drive belt, failed coupling or motor control problem.'),
            ('Leaking water','Torn door boot on front-loaders, loose hoses, cracked tub seal or a failed pump.'),
            ('Shaking and walking across the floor','Worn shock absorbers or suspension rods, or an unbalanced load.'),
            ('Door locked or won\'t lock','Failed door lock assembly or a control board that does not release it.'),
            ('Error code on the display','Codes point to drain, water supply, door or balance problems. Tell us the code when you book.')],
  tips=['Clean the pump filter on front-loaders every few months.','Leave the front-load door open after washing to stop mildew.','Use HE detergent only, and less of it than the cap suggests.','Replace rubber fill hoses with braided steel every 5 years.'],
  faq=[('Why does my front-load washer smell?','Detergent residue and moisture in the door boot and drain filter. Run a hot cleaning cycle monthly and leave the door open between washes. If the smell stays, the boot or drain may need service.'),
       ('Can you fix a washer that shows an error code?','Yes. Error codes narrow the problem down, but we still test the part before replacing it.'),
       ('Do you repair stacked washer-dryer units?','Yes, including laundry centers and stacked front-load pairs.')]),
 dict(slug='dryer-repair', name='Dryer Repair', short='Dryer',
  intro='We repair gas and electric dryers across Greater Pittsburgh. A dryer that runs but won\'t heat, or takes two cycles to dry, is usually a single failed part we can replace the same day.',
  problems=[('Dryer not heating','Blown thermal fuse, failed heating element (electric) or igniter and gas valve coils (gas).'),
            ('Takes too long to dry','Clogged vent line is the most common cause and a real fire risk. We check airflow on every call.'),
            ('Won\'t start','Door switch, start switch, thermal fuse or drive motor.'),
            ('Thumping or squealing','Worn drum rollers, idler pulley or drum belt.'),
            ('Drum not turning','Broken drive belt or failed motor.'),
            ('Gets too hot','Cycling thermostat failure or a blocked vent.')],
  tips=['Clean the lint screen after every load.','Have the full vent line cleaned once a year.','Use rigid or semi-rigid metal vent duct, not plastic foil.','Don\'t overload the drum: clothes need room to tumble.'],
  faq=[('Do you repair gas dryers?','Yes. Our technicians repair both gas and electric dryers, including igniters, flame sensors and gas valve coils.'),
       ('Is a dryer that is too hot dangerous?','It can be. Stop using it and call us. Overheating usually means a blocked vent or a failed thermostat, and both are fire risks.'),
       ('Do you clean dryer vents?','Yes, we check and clear vent blockages as part of dryer repair.')]),
 dict(slug='dishwasher-repair', name='Dishwasher Repair', short='Dishwasher',
  intro='We fix dishwashers that won\'t drain, won\'t clean, leak or won\'t start. Our technicians service built-in and drawer dishwashers in homes and condos across Greater Pittsburgh.',
  problems=[('Not draining','Clogged filter, blocked drain hose or garbage disposal knockout, or a failed drain pump.'),
            ('Dishes not clean','Clogged spray arms, weak wash pump, failed inlet valve or low water temperature.'),
            ('Leaking','Worn door gasket, cracked spray arm, loose hose or a failed pump seal.'),
            ('Won\'t start','Door latch switch, control board, thermal fuse or child lock engaged.'),
            ('Not drying','Failed heating element, rinse aid dispenser empty or vent problem.'),
            ('Error codes','Drain, fill and leak codes. Tell us the code when you book so we can bring the right part.')],
  tips=['Clean the filter at the bottom of the tub every month.','Run the kitchen tap hot before starting a cycle.','Scrape plates, but don\'t pre-rinse: detergent needs something to work on.','Use rinse aid for better drying.'],
  faq=[('Why is there standing water in my dishwasher?','Most often a clogged filter or drain hose. If cleaning the filter doesn\'t help, the drain pump may need replacement.'),
       ('How long does a dishwasher repair take?','Most repairs take under an hour once the part is on hand.'),
       ('Do you install new dishwashers?','Call us about installation. We focus on repair but can advise on the right replacement.')]),
 dict(slug='oven-range-repair', name='Oven & Range Repair', short='Oven & Range',
  intro='We repair gas, electric and induction ranges, wall ovens and cooktops across Greater Pittsburgh. Whether the oven won\'t heat or a burner won\'t light, we diagnose and fix it safely.',
  problems=[('Oven won\'t heat','Failed bake or broil element (electric), weak igniter (gas), or a temperature sensor problem.'),
            ('Burner won\'t light or keeps clicking','Wet or dirty igniter, failed spark module or a cracked spark electrode.'),
            ('Temperature is off','Faulty temperature sensor or a control board that needs calibration.'),
            ('Self-clean lock stuck','Door lock motor or control failure after a self-clean cycle.'),
            ('Electric burner not working','Burned-out surface element, infinite switch or loose terminal block.'),
            ('Control panel dead or showing errors','Failed control board or power supply problem.')],
  tips=['Use self-clean sparingly: the high heat is hard on parts.','Wipe spills from gas burners before they block the ports.','Keep burner caps seated correctly so flames stay even.','If you smell gas, leave the home and call your gas utility first.'],
  faq=[('Do you repair gas ranges?','Yes. We repair igniters, spark modules, burners and gas valves on gas ranges and cooktops.'),
       ('My oven bakes unevenly. Can you fix it?','Usually. It is often a weak element, a bad sensor or a convection fan problem.'),
       ('Do you repair wall ovens and double ovens?','Yes, including built-in and double wall ovens.')]),
 dict(slug='microwave-repair', name='Microwave Repair', short='Microwave',
  intro='We repair over-the-range and built-in microwaves across Greater Pittsburgh. Built-in units are expensive to replace and often simple to repair.',
  problems=[('Runs but won\'t heat','Failed magnetron, high-voltage diode, capacitor or door switch.'),
            ('Sparking inside','Damaged waveguide cover or metal in the cavity. Stop using it until it is checked.'),
            ('Turntable not turning','Failed turntable motor or coupler.'),
            ('Keypad not responding','Worn membrane keypad or control board.'),
            ('Light or exhaust fan out','Burned-out bulb, fan motor or switch on over-the-range units.'),
            ('Door won\'t close or latch','Broken door latch or switch assembly.')],
  tips=['Never run a microwave empty.','Replace the waveguide cover if it is burned or greasy.','Clean the range-hood grease filters monthly.','Don\'t try to repair the inside yourself: capacitors hold a dangerous charge.'],
  faq=[('Is it worth repairing a microwave?','For over-the-range and built-in models, often yes. Countertop units are usually cheaper to replace.'),
       ('Why does my microwave run but not heat?','Usually a failed magnetron, diode or door switch. Our technician will test them safely.'),
       ('Do you repair microwave drawers?','Yes, including Sharp-style and built-in microwave drawers.')]),
]

BRANDS = [
 dict(slug='whirlpool', name='Whirlpool', body='Whirlpool is one of the most common brands in Pittsburgh homes, and its parts are widely available, so most repairs are done on the first visit.',
  issues=['Top-load washers that won\'t drain or spin (drain pump, lid lock, shifter)','Dryers not heating (thermal fuse, heating element)','Refrigerator ice makers and water valves','Dishwashers showing F9 E1 (long drain) or not cleaning']),
 dict(slug='samsung', name='Samsung', body='Samsung refrigerators, washers, dryers and ranges are popular across Greater Pittsburgh. We repair both older and current Samsung models.',
  issues=['Refrigerator ice makers freezing up or ice building in the fresh-food section','Washer codes such as 4C/4E (water supply), 5C/5E (drain), UE/UB (unbalanced) and dC (door)','Dryers not heating','Range igniters and control boards']),
 dict(slug='lg', name='LG', body='We repair LG refrigerators, front-load washers, dryers, dishwashers and ranges throughout Greater Pittsburgh.',
  issues=['Refrigerators not cooling, including linear compressor problems','Washer codes OE (drain), IE (water inlet) and UE (unbalanced)','Dryer d80/d90/d95 codes caused by restricted venting','Dishwasher drain and leak problems']),
 dict(slug='ge', name='GE', body='We service GE, GE Profile and GE Café appliances, plus GE Monogram built-ins.',
  issues=['Refrigerators not cooling (evaporator fan, defrost system)','Dishwashers not draining or not cleaning','Gas range igniters and oven bake elements','Washers and dryers that won\'t start']),
 dict(slug='maytag', name='Maytag', body='Maytag washers and dryers are built to work hard, and most problems come down to wear parts we can replace on site.',
  issues=['Top-load washers with lid lock or drain problems','Dryers not heating or squealing (rollers, belt, idler)','Refrigerators not cooling','Dishwashers not draining']),
 dict(slug='kitchenaid', name='KitchenAid', body='We repair KitchenAid dishwashers, built-in refrigerators, ranges and wall ovens across Greater Pittsburgh.',
  issues=['Dishwashers not cleaning or not drying','Built-in refrigerators not cooling','Wall oven and range temperature problems','Ice maker and dispenser issues']),
 dict(slug='bosch', name='Bosch', body='Bosch dishwashers are one of the most common premium appliances in Pittsburgh kitchens. We also repair Bosch ranges, cooktops and refrigerators.',
  issues=['Dishwasher E24/E25 codes (drain blocked or drain pump blocked)','Dishwasher E15 code (water in the base, leak protection)','Dishwashers not drying','Cooktop and range igniter problems']),
 dict(slug='frigidaire', name='Frigidaire', body='We repair Frigidaire, Frigidaire Gallery and Frigidaire Professional appliances.',
  issues=['Refrigerator ice makers and warm fresh-food sections','Range bake elements and igniters','Dishwashers not draining','Washers and dryers not starting']),
 dict(slug='kenmore', name='Kenmore', body='Kenmore appliances were built by several manufacturers, including Whirlpool, LG and Electrolux. The model number tells us who made yours, so we can order the right part.',
  issues=['Washers not draining or spinning','Dryers not heating','Refrigerators not cooling or leaking','Ranges and ovens not heating']),
 dict(slug='electrolux', name='Electrolux', body='We repair Electrolux refrigerators, front-load washers, dryers, ranges and wall ovens.',
  issues=['Front-load washers with drain or door lock problems','Refrigerators with ice maker or cooling issues','Wall oven temperature and control problems','Dryers not heating']),
 dict(slug='sub-zero', name='Sub-Zero', body='Sub-Zero built-in refrigeration needs a technician who knows built-in systems. We repair Sub-Zero refrigerators, freezers and wine storage.',
  issues=['Units not cooling or running constantly','Dirty condensers causing high temperatures','Ice maker and water valve problems','Door seal and hinge problems']),
 dict(slug='viking', name='Viking', body='Viking professional-style ranges and cooktops are built for serious cooking. We repair Viking gas burners, ovens and refrigeration.',
  issues=['Burners that won\'t light or keep clicking','Oven not reaching temperature','Igniters and spark modules','Built-in refrigerators not cooling']),
]

CITIES = [
 dict(slug='pittsburgh-pa', name='Pittsburgh', county='Allegheny County', zips='', near=['Squirrel Hill', 'Shadyside', 'Mt. Lebanon', 'Wilkinsburg'], body='Pittsburgh is the center of our service area. Our technicians work in neighborhoods across the city, from row houses and older homes to new apartments.'),
 dict(slug='squirrel-hill-pittsburgh', name='Squirrel Hill', county='Pittsburgh, Allegheny County', zips='15217', near=['Greenfield', 'Point Breeze', 'Shadyside', 'Regent Square'], body='Squirrel Hill has many older homes with basement laundry and updated kitchens. Our technicians are used to working in them.'),
 dict(slug='shadyside-pittsburgh', name='Shadyside', county='Pittsburgh, Allegheny County', zips='15232', near=['Squirrel Hill', 'East Liberty', 'Bloomfield'], body='Shadyside homes and apartments often have tight kitchens and stacked laundry. We repair every major brand in them.'),
 dict(slug='bloomfield-pittsburgh', name='Bloomfield', county='Pittsburgh, Allegheny County', zips='15224', near=['Lawrenceville', 'Garfield', 'Shadyside'], body='We repair appliances in Bloomfield row houses and apartments.'),
 dict(slug='lawrenceville-pittsburgh', name='Lawrenceville', county='Pittsburgh, Allegheny County', zips='15201', near=['Bloomfield', 'Strip District', 'Garfield'], body='Lawrenceville has a mix of renovated row houses and new townhomes. We repair older appliances and the newest models.'),
 dict(slug='east-liberty-pittsburgh', name='East Liberty', county='Pittsburgh, Allegheny County', zips='15206', near=['Shadyside', 'Highland Park', 'Garfield'], body='East Liberty homeowners and renters call us for washers, dryers, refrigerators and ranges.'),
 dict(slug='garfield-pittsburgh', name='Garfield', county='Pittsburgh, Allegheny County', zips='15224', near=['Bloomfield', 'East Liberty', 'Lawrenceville'], body='We cover Garfield for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='highland-park-pittsburgh', name='Highland Park', county='Pittsburgh, Allegheny County', zips='15206', near=['East Liberty', 'Lawrenceville', 'Garfield'], body='Highland Park has many older single-family homes. We repair their kitchen and laundry appliances.'),
 dict(slug='point-breeze-pittsburgh', name='Point Breeze', county='Pittsburgh, Allegheny County', zips='15208', near=['Squirrel Hill', 'Regent Square', 'East Liberty'], body='Point Breeze homes often have premium kitchen appliances, and our technicians repair every major brand.'),
 dict(slug='greenfield-pittsburgh', name='Greenfield', county='Pittsburgh, Allegheny County', zips='15207', near=['Squirrel Hill', 'Hazelwood', 'Swisshelm Park'], body='We repair appliances in Greenfield homes for every major brand.'),
 dict(slug='mount-washington-pittsburgh', name='Mount Washington', county='Pittsburgh, Allegheny County', zips='15211', near=['South Side', 'Beechview', 'Carrick'], body='Mount Washington homes are on steep streets with tight access. Our technicians are used to it.'),
 dict(slug='south-side-pittsburgh', name='South Side', county='Pittsburgh, Allegheny County', zips='15203', near=['Mount Washington', 'Carrick', 'Hazelwood'], body='South Side row houses and apartments often have stacked laundry and compact kitchens. We repair them all.'),
 dict(slug='strip-district-pittsburgh', name='Strip District', county='Pittsburgh, Allegheny County', zips='15222', near=['Lawrenceville', 'North Shore', 'Bloomfield'], body='We serve Strip District lofts and apartments with appliance repair for every major brand.'),
 dict(slug='north-shore-pittsburgh', name='North Shore', county='Pittsburgh, Allegheny County', zips='15212', near=['Strip District', 'McKees Rocks'], body='North Shore condos and apartments get the same fast appliance repair as the rest of Greater Pittsburgh.'),
 dict(slug='oakmont-pa', name='Oakmont', county='Allegheny County', zips='15139', near=['Verona', 'Penn Hills', 'Fox Chapel'], body='We repair appliances in Oakmont homes along the Allegheny River and throughout the borough.'),
 dict(slug='monroeville-pa', name='Monroeville', county='Allegheny County', zips='15146', near=['Penn Hills', 'Wilkinsburg', 'Verona'], body='Monroeville is one of the larger communities we serve east of Pittsburgh. We repair every major appliance here.'),
 dict(slug='penn-hills-pa', name='Penn Hills', county='Allegheny County', zips='15235', near=['Monroeville', 'Verona', 'Wilkinsburg'], body='Penn Hills homeowners call us for refrigerators, washers, dryers, dishwashers and ovens.'),
 dict(slug='wilkinsburg-pa', name='Wilkinsburg', county='Allegheny County', zips='15221', near=['Edgewood', 'Regent Square', 'Penn Hills'], body='We cover Wilkinsburg for every major household appliance and brand.'),
 dict(slug='swissvale-pa', name='Swissvale', county='Allegheny County', zips='15218', near=['Edgewood', 'Regent Square', 'Swisshelm Park'], body='We repair appliances in Swissvale homes, from older houses to renovated ones.'),
 dict(slug='edgewood-pa', name='Edgewood', county='Allegheny County', zips='15218', near=['Swissvale', 'Wilkinsburg', 'Regent Square'], body='Edgewood\'s older homes often have basement laundry rooms. We repair washers, dryers and every kitchen appliance.'),
 dict(slug='swisshelm-park-pittsburgh', name='Swisshelm Park', county='Pittsburgh, Allegheny County', zips='15218', near=['Swissvale', 'Greenfield', 'Squirrel Hill'], body='We serve Swisshelm Park with same-day and next-day appliance repair.'),
 dict(slug='regent-square-pittsburgh', name='Regent Square', county='Pittsburgh, Allegheny County', zips='15218', near=['Edgewood', 'Swissvale', 'Point Breeze'], body='Regent Square homes get fast, honest appliance repair from our technicians.'),
 dict(slug='hazelwood-pittsburgh', name='Hazelwood', county='Pittsburgh, Allegheny County', zips='15207', near=['Greenfield', 'South Side', 'Squirrel Hill'], body='We repair appliances in Hazelwood for homeowners and renters.'),
 dict(slug='carrick-pittsburgh', name='Carrick', county='Pittsburgh, Allegheny County', zips='15210', near=['Brookline', 'Mount Washington', 'South Side'], body='Carrick homeowners call us for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='beechview-pittsburgh', name='Beechview', county='Pittsburgh, Allegheny County', zips='15216', near=['Brookline', 'Dormont', 'Mount Washington'], body='We cover Beechview for every major appliance and brand.'),
 dict(slug='brookline-pittsburgh', name='Brookline', county='Pittsburgh, Allegheny County', zips='15226', near=['Beechview', 'Carrick', 'Dormont'], body='Brookline has many established homes, and we repair their kitchen and laundry appliances.'),
 dict(slug='dormont-pa', name='Dormont', county='Allegheny County', zips='15216', near=['Mt. Lebanon', 'Beechview', 'Castle Shannon'], body='We repair appliances in Dormont homes and apartments.'),
 dict(slug='mt-lebanon-pa', name='Mt. Lebanon', county='Allegheny County', zips='15228', near=['Dormont', 'Upper St. Clair', 'Castle Shannon', 'Bethel Park'], body='Mt. Lebanon has many older homes with updated kitchens. We repair premium brands and everyday appliances alike.'),
 dict(slug='bethel-park-pa', name='Bethel Park', county='Allegheny County', zips='15102', near=['Upper St. Clair', 'Mt. Lebanon', 'Castle Shannon'], body='Bethel Park families keep their laundry and kitchen appliances busy, and we keep them running.'),
 dict(slug='castle-shannon-pa', name='Castle Shannon', county='Allegheny County', zips='15234', near=['Mt. Lebanon', 'Dormont', 'Bethel Park'], body='We cover Castle Shannon for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='canonsburg-pa', name='Canonsburg', county='Washington County', zips='15317', near=['Peters Township', 'Bridgeville', 'Upper St. Clair'], body='We repair appliances in Canonsburg and the surrounding part of Washington County.'),
 dict(slug='peters-township-pa', name='Peters Township', county='Washington County', zips='15367', near=['Canonsburg', 'Upper St. Clair', 'Bethel Park'], body='Peters Township has many newer homes with built-in kitchens and laundry pairs. We repair every major brand.'),
 dict(slug='upper-st-clair-pa', name='Upper St. Clair', county='Allegheny County', zips='15241', near=['Mt. Lebanon', 'Bethel Park', 'Peters Township'], body='Upper St. Clair homeowners count on us for repairs on built-in refrigerators, wall ovens and dishwashers.'),
 dict(slug='carnegie-pa', name='Carnegie', county='Allegheny County', zips='15106', near=['Crafton', 'Bridgeville', 'Robinson Township'], body='We serve Carnegie homes with appliance repair for every major brand.'),
 dict(slug='bridgeville-pa', name='Bridgeville', county='Allegheny County', zips='15017', near=['Carnegie', 'Canonsburg', 'Upper St. Clair'], body='We repair appliances in Bridgeville and the nearby South Hills.'),
 dict(slug='crafton-pa', name='Crafton', county='Allegheny County', zips='15205', near=['Ingram', 'Carnegie', 'McKees Rocks'], body='Crafton\'s older homes often have basement laundry and long dryer vents. We repair washers, dryers and kitchen appliances.'),
 dict(slug='ingram-pa', name='Ingram', county='Allegheny County', zips='15205', near=['Crafton', 'McKees Rocks'], body='We cover Ingram for every major household appliance.'),
 dict(slug='mckees-rocks-pa', name='McKees Rocks', county='Allegheny County', zips='15136', near=['Kennedy Township', 'Ingram', 'North Shore'], body='We repair appliances in McKees Rocks homes and apartments.'),
 dict(slug='kennedy-township-pa', name='Kennedy Township', county='Allegheny County', zips='15136', near=['McKees Rocks', 'Robinson Township'], body='Kennedy Township homeowners get the same fast service as the rest of Greater Pittsburgh.'),
 dict(slug='robinson-township-pa', name='Robinson Township', county='Allegheny County', zips='', near=['Kennedy Township', 'Carnegie', 'Crafton'], body='Robinson Township has many newer homes and apartments. We repair every major appliance and brand there.'),
 dict(slug='cranberry-township-pa', name='Cranberry Township', county='Butler County', zips='16066', near=['Wexford', 'Mars', 'Gibsonia'], body='Cranberry Township is one of the busiest areas we serve north of Pittsburgh. Many homes here have high-efficiency laundry and French-door refrigerators.'),
 dict(slug='wexford-pa', name='Wexford', county='Allegheny County', zips='15090', near=['Cranberry Township', 'Allison Park', 'Gibsonia'], body='We repair appliances in Wexford homes, from established neighborhoods to new construction.'),
 dict(slug='mars-pa', name='Mars', county='Butler County', zips='16046', near=['Cranberry Township', 'Gibsonia', 'Wexford'], body='We cover Mars and the surrounding part of Butler County.'),
 dict(slug='allison-park-pa', name='Allison Park', county='Allegheny County', zips='15101', near=['Hampton Township', 'Wexford', 'Gibsonia'], body='Allison Park homeowners call us for refrigerators, washers, dryers, dishwashers and ovens.'),
 dict(slug='hampton-township-pa', name='Hampton Township', county='Allegheny County', zips='15101', near=['Allison Park', 'Gibsonia', 'Fox Chapel'], body='We repair appliances across Hampton Township for every major brand.'),
 dict(slug='gibsonia-pa', name='Gibsonia', county='Allegheny County', zips='15044', near=['Hampton Township', 'Wexford', 'Mars'], body='We serve Gibsonia with same-day and next-day appliance repair.'),
 dict(slug='fox-chapel-pa', name='Fox Chapel', county='Allegheny County', zips='15238', near=["O'Hara Township", 'Oakmont', 'Hampton Township'], body='Fox Chapel homes often have premium built-in appliances. We repair Sub-Zero, Viking, Bosch, KitchenAid and every other major brand.'),
 dict(slug='ohara-township-pa', name='O\'Hara Township', county='Allegheny County', zips='15238', near=['Fox Chapel', 'Hampton Township'], body='We cover O\'Hara Township for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='verona-pa', name='Verona', county='Allegheny County', zips='15147', near=['Oakmont', 'Penn Hills'], body='We repair appliances in Verona homes along the Allegheny River.'),
]

GTAG = '''<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18185127951"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-18185127951');</script>'''


FORM_TPL = open('tools/form_tpl.html').read()
def booking_section(path, appliance):
    f = FORM_TPL.replace('method="POST">','method="POST">\n        <input type="hidden" name="landing_page" value="'+path+'">',1)
    if appliance:
        f = f.replace('<option>'+appliance+'</option>','<option selected>'+appliance+'</option>',1)
    return f'''<section class="book-section" id="book"><div class="container book-grid">
<div><h2>Book your repair online</h2><p>Takes about 60 seconds. We call you back to confirm a 2-hour arrival window.</p>
<ul class="list"><li>Diagnostic fee waived with repair</li><li>Flat-rate price before any work begins</li><li>90-day warranty on every repair</li><li>Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a></li></ul></div>
<div class="booking-card"><h3>Book a Repair</h3><p class="sub">⚡ We call you back within minutes. Book online 24/7.</p>
{f}
</div></div></section>'''

def e(s): return html.escape(s, quote=True)

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

BUSINESS_ID = SITE + '/#business'

def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}

def faq_ld(faq):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}

def nav_links():
    s = ''.join(f'<a href="/{x["slug"]}/">{e(x["name"])}</a>' for x in SERVICES)
    return s

def page(path, title, desc, h1, lead, body, crumbs, extra_ld=(), appliance=None):
    url = SITE + path
    crumb_html = ' › '.join(f'<a href="{u}">{e(n)}</a>' for n,u in crumbs[:-1]) + ' › ' + e(crumbs[-1][0])
    lds = [crumbs_ld(crumbs)] + list(extra_ld)
    svc = ''.join(f'<li><a href="/{x["slug"]}/">{e(x["short"])}</a></li>' for x in SERVICES)
    areas = ''.join(f'<li><a href="/areas/{x["slug"]}/">{e(x["name"])}</a></li>' for x in CITIES[:6])
    brands = ''.join(f'<li><a href="/brands/{x["slug"]}-appliance-repair/">{e(x["name"])}</a></li>' for x in BRANDS[:6])
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="geo.region" content="US-PA"><meta name="geo.placename" content="Pittsburgh">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/logo.png">
<link rel="icon" type="image/png" href="/assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
{GTAG}
{''.join(ld(x) for x in lds)}
</head>
<body>
<header><div class="container header-inner">
<a href="/" class="logo"><img src="/assets/logo.webp" alt="Pittsburgh Appliance Fix" width="162" height="45" style="border-radius:6px"></a>
<nav class="top-nav"><a href="/#services">Services</a><a href="/areas/">Areas</a><a href="/guides/">Guides</a><a href="/blog/">Blog</a></nav>
<div class="header-ctas"><a href="tel:{TEL}" class="btn-outline hide-sm">📞 {PHONE}</a><a href="#book" class="btn-primary">Book Online</a></div>
</div></header>
<div class="hero"><div class="container">
<div class="crumbs">{crumb_html}</div>
<h1>{h1}</h1>
<p class="lead">{e(lead)}</p>
<div class="hero-ctas"><a href="tel:{TEL}" class="btn-primary">📞 Call {PHONE}</a><a href="#book" class="btn-outline">Book Online 24/7 →</a></div>
<ul class="chips"><li>Diagnostic fee waived with repair</li><li>90-day repair warranty</li><li>Licensed &amp; insured</li><li>Same & next-day service</li></ul>
</div></div>
<main>
{body}
{booking_section(path, appliance)}
</main>
<div class="cta"><div class="container">
<h2>Need an appliance fixed?</h2>
<p>Call us 24/7 for same or next-day service. {HOURS}.</p>
<div class="hero-ctas" style="justify-content:center"><a href="tel:{TEL}" class="btn-primary btn-light">📞 {PHONE}</a><a href="#book" class="btn-outline">Book Online →</a></div>
</div></div>
<footer><div class="container">
<div class="footer-grid">
<div><a href="/"><img src="/assets/logo-footer.png" alt="Pittsburgh Appliance Fix" width="162" height="45" style="border-radius:6px"></a>
<p style="margin-top:12px">Appliance repair across Greater Pittsburgh. Pittsburgh Appliance Fix is a service brand of <strong>Pro-One Appliance Repair</strong>, a registered Pennsylvania fictitious name (#15299292) of G-Pro Appliance Repair LLC.</p>
<p>📞 <a href="tel:{TEL}">{PHONE}</a><br>📍 Greater Pittsburgh, PA<br>🕐 {HOURS}</p></div>
<div><h5>Services</h5><ul>{svc}</ul></div>
<div><h5>Areas</h5><ul>{areas}<li><a href="/areas/">All areas</a></li></ul></div>
<div><h5>Brands</h5><ul>{brands}<li><a href="/brands/">All brands</a></li></ul></div>
</div>
<div class="footer-bottom"><a href="/pricing/">Pricing</a> · <a href="/guides/">Repair Guides</a> · <a href="/blog/">Tips &amp; Guides</a> · <a href="/about/">About</a> · <a href="/areas/">Service Areas</a> · <a href="/brands/">Brands</a><br>© 2026 Pro-One Appliance Repair. All rights reserved. · Licensed · Insured · Bonded</div>
</div></footer>
<div class="mobile-bar"><a href="tel:{TEL}" class="mb-call">📞 Call Now</a><a href="#book" class="mb-book">📅 Book Online</a></div>
<script src="/assets/booking.js?v={JSV}" defer></script>
<script>
/* Mobile Call/Book bar: hidden on first screen, slides in after scrolling */
(function(){{var b=document.querySelector('.mobile-bar');if(!b)return;function t(){{b.classList.toggle('show',window.scrollY>window.innerHeight*0.6)}}window.addEventListener('scroll',t,{{passive:true}});t();}})();
</script>
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(doc)
    return path

def links_block(title, items):
    return f'<h3 style="margin-top:22px">{e(title)}</h3><div class="links">' + ''.join(f'<a href="{u}">{e(n)}</a>' for n,u in items) + '</div>'

svc_links = [(x['name'], f'/{x["slug"]}/') for x in SERVICES]
city_links = [(x['name'], f'/areas/{x["slug"]}/') for x in CITIES]
brand_links = [(x['name']+' Repair', f'/brands/{x["slug"]}-appliance-repair/') for x in BRANDS]

paths = []
H = ('Home','/')

for s in SERVICES:
    probs = ''.join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t,d in s['problems'])
    tips = ''.join(f'<li>{e(t)}</li>' for t in s['tips'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in s['faq'])
    body = f'''<section><div class="container">
<h2>{e(s["name"])} in Pittsburgh, PA</h2>
<p>{e(s["intro"])}</p>
<p>Every visit starts with a full diagnosis. The diagnostic fee is waived when you go ahead with the repair. You get a flat-rate price before any work begins, and every repair carries our 90-day workmanship warranty.</p>
</div></section>
<section class="alt"><div class="container">
<h2>Common {e(s["short"].lower())} problems we fix</h2>
<div class="grid">{probs}</div>
</div></section>
<section><div class="container">
<h2>How to keep your {e(s["short"].lower())} running longer</h2>
<ul class="list">{tips}</ul>
</div></section>
<section class="alt faq"><div class="container">
<h2>{e(s["short"])} repair questions</h2>
{faq}
</div></section>
<section><div class="container">
<h2>Where we provide {e(s["name"].lower())}</h2>
<p>We cover Pittsburgh and the surrounding suburbs across Allegheny, Washington and Butler counties.</p>
{links_block("Service areas", city_links)}
{links_block("Brands we repair", brand_links)}
{links_block("Other services", [l for l in svc_links if l[1]!=f"/{s['slug']}/"])}
</div></section>'''
    service_ld = {"@context":"https://schema.org","@type":"Service","serviceType":s['name'],"name":s['name']+' in Pittsburgh, PA',"provider":{"@id":BUSINESS_ID},"areaServed":{"@type":"City","name":"Pittsburgh","containedInPlace":{"@type":"State","name":"Pennsylvania"}},"url":SITE+f'/{s["slug"]}/'}
    paths.append(page(f'/{s["slug"]}/', f'{s["name"]} Pittsburgh, PA | Same-Day Service', f'{s["name"]} in Pittsburgh and nearby suburbs. Same-day service, Diagnostic fee waived with repair, 90-day warranty. Call {PHONE}.',
        f'{e(s["name"])} in <span class="accent">Pittsburgh, PA</span>', f'Same-day {s["name"].lower()} across Greater Pittsburgh. All major brands, flat-rate pricing, done right the first time.', body, [H,(s['name'],f'/{s["slug"]}/')], [service_ld, faq_ld(s['faq'])], appliance=APP[s['slug']]))

for b in BRANDS:
    iss = ''.join(f'<li>{e(i)}</li>' for i in b['issues'])
    svc = ''.join(f'<div class="card"><h3>{e(b["name"])} {e(x["short"].lower())} repair</h3><p>{e(x["problems"][0][0])}, {e(x["problems"][1][0].lower())} and more.</p></div>' for x in SERVICES)
    body = f'''<section><div class="container">
<h2>{e(b["name"])} appliance repair in Greater Pittsburgh</h2>
<p>{e(b["body"])}</p>
<p>Pittsburgh Appliance Fix is an independent repair company and is not affiliated with {e(b["name"])}. Our technicians work on {e(b["name"])} appliances every week, use quality replacement parts, and back every repair with a 90-day workmanship warranty.</p>
<h3 style="margin-top:20px">Common {e(b["name"])} problems we fix</h3>
<ul class="list">{iss}</ul>
<p>When you book, tell us the model number (usually on a sticker inside the door or on the back) and any error code. It helps us bring the right part on the first visit.</p>
</div></section>
<section class="alt"><div class="container">
<h2>{e(b["name"])} appliances we repair</h2>
<div class="grid">{svc}</div>
</div></section>
<section><div class="container">
{links_block("Services", svc_links)}
{links_block("Service areas", city_links)}
{links_block("Other brands", [l for l in brand_links if not l[1].startswith(f"/brands/{b['slug']}-")])}
</div></section>'''
    p = f'/brands/{b["slug"]}-appliance-repair/'
    paths.append(page(p, f'{b["name"]} Appliance Repair Pittsburgh, PA | Same-Day', f'{b["name"]} refrigerator, washer, dryer, dishwasher and oven repair in Pittsburgh. Diagnostic fee waived with repair, 90-day warranty. Call {PHONE}.',
        f'{e(b["name"])} Appliance Repair in <span class="accent">Pittsburgh</span>', f'Fast, honest repair for {b["name"]} appliances across Greater Pittsburgh.', body, [H,('Brands','/brands/'),(b['name'],p)]))

for c in CITIES:
    svc = ''.join(f'<div class="card"><h3><a href="/{x["slug"]}/" style="color:inherit">{e(x["name"])}</a></h3><p>{e(x["problems"][0][0])}, {e(x["problems"][1][0].lower())}, {e(x["problems"][2][0].lower())}.</p></div>' for x in SERVICES)
    near = [(n, None) for n in c['near']]
    near_links = [(x['name'], f'/areas/{x["slug"]}/') for x in CITIES if x['name'] in c['near']]
    body = f'''<section><div class="container">
<h2>Appliance repair in {e(c["name"])}, PA</h2>
<p>{e(c["body"])}</p>
<p>We serve all of {e(c["name"])} ({e(c["county"])}){(', ZIP code'+('s' if ',' in c['zips'] else '')+' '+e(c['zips'])) if c['zips'] else ''}, plus nearby {e(", ".join(c["near"]))}. Call us 24/7 for same or next-day service, or book online any time and we\'ll call you to confirm.</p>
<p>The diagnostic fee is waived when you go ahead with the repair. You get a flat-rate price before work begins, and every repair has a 90-day workmanship warranty.</p>
</div></section>
<section class="alt"><div class="container">
<h2>Appliances we repair in {e(c["name"])}</h2>
<div class="grid">{svc}</div>
</div></section>
<section><div class="container">
<h2>Brands we service in {e(c["name"])}</h2>
<p>Whirlpool, Samsung, LG, GE, Maytag, KitchenAid, Bosch, Frigidaire, Kenmore, Electrolux, Sub-Zero, Viking and more.</p>
{links_block("Brand repair", brand_links)}
{links_block("Nearby areas", near_links + [("All service areas","/areas/")])}
</div></section>'''
    p = f'/areas/{c["slug"]}/'
    svc_ld = {"@context":"https://schema.org","@type":"Service","serviceType":"Appliance Repair","name":f'Appliance Repair in {c["name"]}, PA',"provider":{"@id":BUSINESS_ID},"areaServed":{"@type":"Place","name":f'{c["name"]}, PA'},"url":SITE+p}
    paths.append(page(p, (f'Appliance Repair {c["name"]}, Pittsburgh PA' if c['slug'].endswith('-pittsburgh') else f'Appliance Repair {c["name"]}, PA')+' | Same-Day Service', f'Appliance repair in {c["name"]}, PA{(' ('+c["zips"]+')') if c['zips'] and len(c['zips'])<30 else ''}. Refrigerator, washer, dryer, dishwasher and oven repair. Diagnostic fee waived with repair. Call {PHONE}.',
        f'Appliance Repair in <span class="accent">{e(c["name"])}, PA</span>', f'Same-day refrigerator, washer, dryer, dishwasher and oven repair in {c["name"]} and nearby.', body, [H,('Service Areas','/areas/'),(c['name'],p)], [svc_ld]))

# hub pages
ALL_AREAS = ['Pittsburgh', 'Squirrel Hill', 'Shadyside', 'Bloomfield', 'Lawrenceville', 'East Liberty', 'Garfield', 'Highland Park', 'Point Breeze', 'Greenfield', 'Mount Washington', 'South Side', 'Strip District', 'North Shore', 'Oakmont', 'Monroeville', 'Penn Hills', 'Wilkinsburg', 'Swissvale', 'Edgewood', 'Swisshelm Park', 'Regent Square', 'Hazelwood', 'Carrick', 'Beechview', 'Brookline', 'Dormont', 'Mt. Lebanon', 'Bethel Park', 'Castle Shannon', 'Canonsburg', 'Peters Township', 'Upper St. Clair', 'Carnegie', 'Bridgeville', 'Crafton', 'Ingram', 'McKees Rocks', 'Kennedy Township', 'Robinson Township', 'Cranberry Township', 'Wexford', 'Mars', 'Allison Park', 'Hampton Township', 'Gibsonia', 'Fox Chapel', "O'Hara Township", 'Verona']
body = f'''<section><div class="container">
<h2>Areas we serve</h2>
<p>Our technicians cover Pittsburgh and the surrounding suburbs in Allegheny, Washington and Butler counties.</p>
{links_block("Area pages", city_links)}
{('<h3 style="margin-top:22px">Also serving</h3><p>'+e(", ".join(_rest))+'.</p>') if (_rest:=[a for a in ALL_AREAS if a not in [c["name"] for c in CITIES]]) else ''}
{links_block("Services", svc_links)}
</div></section>'''
paths.append(page('/areas/', 'Service Areas | Pittsburgh Appliance Fix', f'Appliance repair across Greater Pittsburgh: Squirrel Hill, Shadyside, Bloomfield, Lawrenceville, East Liberty and 40+ more communities. Call {PHONE}.',
    'Appliance Repair <span class="accent">Service Areas</span>', 'Same-day appliance repair across Greater Pittsburgh and Western Pennsylvania.', body, [H,('Service Areas','/areas/')]))
body = f'''<section><div class="container">
<h2>Brands we repair</h2>
<p>We repair every major appliance brand. Pittsburgh Appliance Fix is an independent repair company and is not affiliated with these manufacturers.</p>
{links_block("Brand pages", brand_links)}
{links_block("Services", svc_links)}
</div></section>'''
paths.append(page('/brands/', 'Appliance Brands We Repair | Pittsburgh Appliance Fix', f'Whirlpool, Samsung, LG, GE, Bosch, KitchenAid, Sub-Zero and more. Appliance repair across Greater Pittsburgh. Call {PHONE}.',
    'Appliance Brands <span class="accent">We Repair</span>', 'Every major brand, repaired by experienced local technicians.', body, [H,('Brands','/brands/')]))

open('tools/paths.json','w').write(json.dumps(paths))
print(len(paths))
