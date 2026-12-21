"""Learning Centre articles. Add a new entry to ARTICLES (and a card in LC_CATS in build.py) to add a topic.
Each section is (heading, html). Written by the school as educational guidance, not official DVSA text."""

def ul(*i): return "<ul>" + "".join("<li>%s</li>" % x for x in i) + "</ul>"
def ol(*i): return "<ol>" + "".join("<li>%s</li>" % x for x in i) + "</ol>"
def dl(**kw): return "<dl>" + "".join("<dt>%s</dt><dd>%s</dd>" % (k.replace("_", " "), v) for k, v in kw.items()) + "</dl>"
def qa(*pairs): return "".join("<details><summary>%s</summary><div><p>%s</p></div></details>" % p for p in pairs)
GOV = ("GOV.UK: Driving test", "https://www.gov.uk/driving-test")
HC = ("The Highway Code (GOV.UK)", "https://www.gov.uk/guidance/the-highway-code")
TECH = "<p>Techniques differ between instructors and cars. Treat these as a guide and follow your instructor's advice. Observation and safety always come before a memorised sequence.</p>"

def manoeuvre(when, setup, steps, obs, mistakes, fix, exam, practice):
    return dl(When_it_is_useful=when, Setup=setup, Observations=obs, Common_mistakes=mistakes, Correcting_safely=fix, What_the_examiner_assesses=exam, Practice_advice=practice).replace("<dt>Observations", "<dt>Steps</dt><dd>" + steps + "</dd><dt>Observations")

ARTICLES = {
"how-to-drive": dict(title="How to drive a car", desc="Cockpit drill, pedals, gears, moving off, junctions and observation explained for beginners.",
 intro="A step-by-step guide to the core skills of driving. Topics run from beginner to more advanced. Practise each with your instructor before trying it alone.",
 rel=["manoeuvres", "show-me-tell-me", "practical-test"], sources=[HC, ("GOV.UK: Learn to drive", "https://www.gov.uk/learn-to-drive-a-car")],
 sections=[
 ("Beginner: the cockpit drill", "<p>Before you move, make sure the car is set up for you. A common check is <strong>doors, seat, steering, seat belt, mirrors</strong>.</p>" + ul("Doors: all closed.", "Seat: adjust so you can press the pedals fully and reach the wheel without stretching.", "Head restraint: top level with your eyes or the tops of your ears, close to the back of your head.", "Steering wheel: comfortable, with your arms slightly bent.", "Seat belt on and clear of twists.", "Mirrors: set so you can see clearly behind and to both sides.")),
 ("Beginner: pedals and gears", "<p>In a manual car the pedals are, left to right, <strong>clutch, brake, accelerator</strong>. An automatic has just brake and accelerator. The gear stick selects gears; the handbrake (or electric parking brake) holds the car when stopped.</p>" + ul("Use your right foot for both brake and accelerator in an automatic.", "In a manual, the left foot is only for the clutch.", "Check the gear stick is in neutral (or P in an automatic) before starting the engine.")),
 ("Beginner: moving off and stopping", "<p>Use a routine every time: <strong>prepare</strong> (clutch, gear, handbrake, mirrors), <strong>observe</strong> (all-round, including the blind spot) and <strong>move</strong> only when safe.</p><p>In a manual, find the <strong>biting point</strong>: raise the clutch until the engine note changes slightly. Holding it there gives slow, controlled movement, known as clutch control. To stop, check your mirrors, brake smoothly and press the clutch just before the car stops, so the engine doesn't stall.</p>"),
 ("Beginner: changing gears and steering", "<p>Change gear when the speed suits it, not on a fixed schedule. Brake first, then change gear, so you are not braking and changing at once.</p><p>There is no single correct way to steer. Push-pull and hand-over-hand are both used. What matters is smooth, accurate control with both hands available to the wheel most of the time.</p>"),
 ("Beginner: mirrors and signals", "<p>Use <strong>mirrors, signal, manoeuvre</strong> before changing speed or direction. Look in the mirrors early, signal clearly for others, then act. Cancel the signal afterwards. A signal informs others, it does not give you priority.</p>"),
 ("Intermediate: meeting traffic and passing parked cars", "<p>On narrow roads, the side with an obstruction (such as parked cars) should give way. Be prepared to stop and let oncoming traffic through. Watch for car doors opening, children and people stepping out.</p>"),
 ("Intermediate: junctions", "<p>Approach every junction in a steady order: <strong>mirrors, signal, position, speed, look</strong>. Slow down early so you can observe, then decide. Don't edge forward until you can see enough to go safely.</p>" + ul("<strong>Turning left:</strong> position near the left, watch for cyclists and pedestrians.", "<strong>Turning right:</strong> position towards the middle or as the road markings direct, and give way to oncoming traffic.", "<strong>Crossroads:</strong> check each approach; don't assume other drivers will give way.", "<strong>Emerging:</strong> stop or slow at the line, look right, left and right again, then go only when clear.")),
 ("Intermediate: traffic lights and pedestrian crossings", "<p>At traffic lights, red means stop and amber means stop unless you are so close that stopping might cause an accident. At a zebra crossing, give way to anyone who has stepped onto it. At crossings with a flashing amber light, give way to pedestrians still on the crossing and go only when it is clear.</p>"),
 ("Developing further: speed and following distance", "<p>Drive at a speed that lets you stop within the distance you can see to be clear. In good conditions allow at least a <strong>two-second gap</strong> to the vehicle ahead, and more in poor weather. At 30 mph a typical overall stopping distance is about 23 metres.</p>"),
 ("Developing further: observation", "<p>Good observation means scanning continuously: far ahead, near, to the sides and in your mirrors, then planning early. Look for clues, such as brake lights, pedestrians near the kerb or a van parked at a junction. This habit is what makes drivers safer, and examiners want to see it.</p>")]),

"manoeuvres": dict(title="Manoeuvres", desc="Parallel parking, bay parking and pulling up on the right and reversing, explained step by step.",
 intro="On the test you will be asked to do one reversing exercise. These guides explain each one, but there is no single approved method. Judge what is around you and adapt.",
 rel=["practical-test", "how-to-drive", "driving-dictionary"], sources=[("GOV.UK: What happens during the test", "https://www.gov.uk/driving-test/what-happens-during-the-test"), GOV],
 sections=[
 ("Before any manoeuvre", TECH + "<p>Whichever exercise you do, you need <strong>effective all-round observation</strong>: look over your shoulders, in the mirrors and through the windows, and stop if someone approaches. Move slowly, with clutch control in a manual car. Check your position as you go: if you are not where you want to be, stop, check and adjust. It is perfectly acceptable to pull forward and correct."),
 ("Parallel parking", manoeuvre(
   "Parking at the side of the road between other cars.",
   "Choose a space comfortably longer than your car. Stop alongside the car in front, close and parallel. Check for traffic and pedestrians, and signal if it helps others.",
   ol("Select reverse and check all-round observation, including blind spots.", "Reverse slowly, steering towards the kerb until the car is angled in.", "Straighten the wheel when your rear is clear of the car in front, and keep checking around.", "Steer the other way to bring the front of the car in.", "Straighten up so you are parallel and reasonably close to the kerb."),
   "Look all around before and during the move. Watch the front of your car as it swings out, and check for pedestrians and cyclists.",
   "Reversing too fast, turning the wheel at the wrong moment, or not looking before the car's front swings out.",
   "Stop, check around, and pull forward to reset if you are too close to the kerb, a car, or at too sharp an angle.",
   "Control, accuracy, observation and consideration for others. Finishing in a reasonable position without hitting the kerb.",
   "Practise in a quiet street using two cones or bins, then with real cars. Your instructor will show reference points that suit your car.")),
 ("Bay parking: reverse in", manoeuvre(
   "Car parks and any marked bay.",
   "Drive past the bay you want, leaving room to steer in. Check around and signal where needed.",
   ol("Stop in a position that lets you turn in smoothly.", "Reverse slowly and steer into the bay.", "Straighten up so the car sits reasonably centred between the lines.", "Stop in a safe position within the bay."),
   "All-round, especially the swing of the front end and traffic or people moving in the car park.",
   "Starting too close to the bay, going too fast, or ending up crooked.",
   "Stop, then pull forward to realign before reversing again. Re-do it as many times as needed to be safe.",
   "Accuracy, control and observation. Being reasonably within the bay.",
   "Practise on empty car-park bays. Try different bays so you learn to judge space.")),
 ("Bay parking: drive in forwards", manoeuvre(
   "Where you want to reverse out afterwards (e.g. for a better view).",
   "Check the space is clear, signal and approach with enough room to turn.",
   ol("Slow down and steer into the bay.", "Straighten up and stop within the lines.", "When asked, reverse out slowly with full observation and rejoin the road safely."),
   "Pedestrians and cars moving behind you matter most when reversing out. Stop for anyone approaching.",
   "Cutting the corner or not looking behind before reversing out.",
   "Stop and reverse out again, or pull forward and re-position.",
   "Smooth control, correct position and safe observation throughout.",
   "Practise both parking forwards and reversing out in a quiet car park.")),
 ("Pull up on the right and reverse", manoeuvre(
   "Practising controlled reversing in a straight line, or when you need to reverse a short distance on the road.",
   "The examiner will ask you to pull up on the right-hand side of the road, at a safe, legal place. Check all around and stop parallel to the kerb.",
   ol("Select reverse and check all around.", "Reverse slowly, about two car lengths, keeping a steady course.", "Stop, and prepare to move off again with full observation."),
   "Look through the rear window and over your shoulders, and stop if anything approaches.",
   "Swinging wide or drifting towards or away from the kerb.",
   "Stop, pull forward if needed, and straighten. Correct gently and keep looking.",
   "Steady control, observation, and keeping a reasonable position.",
   "Practise on a straight, quiet road with a landmark to aim for.")),
 ("Judging space and positioning", "<p>Learn how much room your car needs by comparing it with gaps and markings. Check where the front and rear of the car are in relation to the kerb, lines and other cars. If you feel unsure, stop and review. Examiners are looking at control and safety, not perfection.</p>")]),

"practical-test": dict(title="Practical driving test", desc="What happens on the UK practical driving test, how it's marked and how to prepare.",
 intro="This overview explains the test in plain English. For the latest rules see GOV.UK.", rel=["show-me-tell-me", "independent-driving", "manoeuvres"], sources=[GOV, ("DVSA: Driving test marking", "https://www.gov.uk/driving-test/what-happens-during-the-test")],
 sections=[
 ("What happens on the day", "<p>The test is usually around 40 minutes. It has:</p>" + ul("An eyesight check (failing it ends the test).", "Two vehicle safety questions, one tell me and one show me. See <a href='../show-me-tell-me/'>Show Me, Tell Me</a>.", "General driving on a range of roads, including independent driving.", "One reversing exercise: parallel park, bay park, or pull up on the right and reverse.")),
 ("How you are marked", "<p>The examiner records faults. <strong>Driving faults</strong> are minor mistakes; you can pass with up to 15 of them. A <strong>serious fault</strong> is potentially dangerous, and a <strong>dangerous fault</strong> actually involves danger. Either of those fails the test. If the examiner needs to step in for safety, the test ends.</p>"),
 ("Common reasons for failing", "<p>The most common problems are about habits, not tricks:</p>" + ul("Observation at junctions, such as not looking properly before emerging.", "Mirror use before signalling or changing speed or direction.", "Control of speed and position on the road.", "Reverse parking observation.")),
 ("Preparing in the weeks before", ul("Keep up regular lessons and practise between them if you can.", "Ask your instructor for a mock test and honest feedback.", "Learn your Show Me, Tell Me questions on <a href='../show-me-tell-me/'>our flashcards</a>.", "Practise on different roads. Test routes are not published, so don't try to memorise them.", "Get rest and eat before the test.")),
 ("What to bring", "<p>Bring your photocard driving licence. If you need glasses to drive, wear them. Check GOV.UK for any other documents, and arrive in good time.</p>"),
 ("Managing nerves", "<p>Some nerves are normal. Breathe slowly, take your time, and remember that one mistake doesn't mean a fail. If you make a mistake, put it behind you and keep driving well. Nothing guarantees a pass, but being prepared helps you feel calm.</p>"),
 ("After the test", "<p>If you pass, you can start driving straight away if you have suitable insurance. If you don't pass, ask for feedback and use it. You must wait before taking another test. See GOV.UK for the current waiting time.</p>")]),

"independent-driving": dict(title="Independent driving", desc="How independent driving works on the practical test, with tips on sat navs, signs and missed turns.",
 intro="During the test you will drive for a while without step-by-step directions from the examiner. You will follow either traffic signs or a sat nav, and it is your choice how to manage that.",
 rel=["practical-test", "how-to-drive"], sources=[("GOV.UK: What happens during the test", "https://www.gov.uk/driving-test/what-happens-during-the-test")],
 sections=[
 ("Following signs or a sat nav", "<p>The examiner may ask you to follow road signs to a place or follow directions from a sat nav. The examiner sets up the sat nav, and you drive. You can ask if you have any questions before you start.</p>"),
 ("Verbal directions", "<p>Listen to the full instruction, then repeat it back if you need to. If you are unsure, ask the examiner to confirm. Don't be afraid to clarify.</p>"),
 ("Unfamiliar junctions and lanes", "<p>Plan early. Read signs and markings, choose the correct lane in good time, and keep your observation going. Don't make sudden changes at the last second.</p>"),
 ("If you take a wrong turn", "<p><strong>Missing a turn is not automatically a driving fault.</strong> What matters is that you drive safely. If you realise you've gone the wrong way, carry on safely and the examiner will guide you back. Never swerve or brake suddenly to correct a mistake.</p>"),
 ("Roundabouts", "<p>Look at the signs on the approach to find the exit you need. Get into the correct lane early, signal, give way to traffic from the right, and check the exit is clear before you leave.</p>"),
 ("Making your own decisions", "<p>Independent driving shows examiners that you can think for yourself. Use the same observation, mirror and speed habits you use at all times, and take extra time to read the road if you need to.</p>")]),

"hazard-perception": dict(title="Hazard perception", desc="How the hazard perception test works, scoring and how to practise effectively.",
 intro="The hazard perception test is the second part of the theory test. It measures how soon you notice hazards that develop on the road.",
 rel=["theory-test", "how-to-drive"], sources=[("GOV.UK: Hazard perception test", "https://www.gov.uk/theory-test/hazard-perception-test"), ("GOV.UK: Pass mark and result", "https://www.gov.uk/theory-test/pass-mark-and-result")],
 sections=[
 ("How the test works", "<p>You watch 14 video clips of everyday road scenes. Each has at least one <strong>developing hazard</strong>, and one clip has two. You score up to 5 points for each developing hazard, depending on how early you respond. The pass mark is 44 out of 75, and you must pass this and the multiple-choice part in the same sitting.</p>"),
 ("Potential and developing hazards", "<p>A <em>potential</em> hazard is something that could cause a problem, like a parked car or a child on a pavement. A <em>developing</em> hazard is when it starts to become a problem, such as the car pulling out or the child running towards the road. You score for spotting a developing hazard as it starts to happen.</p>"),
 ("Common mistakes", ul("Clicking constantly or in a pattern. This can score zero for that clip.", "Clicking too late, after the hazard is already obvious.", "Clicking at hazards that won't change what you do, such as a parked car that stays put.")),
 ("How to practise", "<p>Practise in real life. As a passenger or a driver, say out loud what could develop into a problem and what you would do. Then try the official or licensed practice clips when you revise, and use our text exercises below.</p>"),
 ("Text-based practice scenarios", "<p>These are written exercises for building awareness. They are not the official CGI test.</p>" + qa(("A bus is stopped at the side of the road with passengers getting off. What might develop?", "People may step out from the front of the bus, or the bus may pull away. The hazard develops when someone starts to cross or the bus indicates and moves."), ("You approach a side road on the left and see a car waiting to emerge. What might develop?", "The driver might pull out without seeing you. The hazard develops when the car begins to move forward."), ("A ball rolls into the road between parked cars. What might develop?", "A child may run out after it. The ball is a clue, so slow down and be ready to stop."), ("A cyclist ahead moves to the right edge of the lane. What might develop?", "They may be about to turn right, or avoid a drain or parked car. Watch and give plenty of room."))),
 ]),

"adverse-weather": dict(title="Adverse weather", desc="Driving safely in rain, fog, snow, ice and wind: stopping distances, lights and speed.",
 intro="Weather changes how a car grips, how far you can see and how long you need to stop. Slow down, leave more space and think ahead.",
 rel=["how-to-drive", "driving-laws"], sources=[HC, ("Highway Code: Weather conditions", "https://www.gov.uk/guidance/the-highway-code/driving-in-adverse-weather-conditions-226-to-237")],
 sections=[
 ("Rain", "<p>Stopping distances are <strong>at least double</strong> in the wet. Use dipped headlights when visibility is reduced. Slow down, stay further back, and brake early and gently.</p>"),
 ("Aquaplaning", "<p>This happens when your tyres ride on water and lose contact with the road. The steering may feel light. Ease off the accelerator, don't brake hard or turn sharply, and let the car slow until you regain grip.</p>"),
 ("Fog and reduced visibility", "<p>Use dipped headlights, and slow down so you can stop within the distance you can see. Use fog lights only when visibility is seriously reduced, generally when you can't see more than about 100 metres, and switch them off when it clears. Don't follow other lights too closely.</p>"),
 ("Snow and ice", "<p>Stopping distances can be up to ten times longer on ice. Drive gently: pull away smoothly, use higher gears where appropriate, and avoid sudden braking or steering. If conditions are very bad, consider whether you need to travel at all.</p>"),
 ("Strong wind", "<p>Wind can push the car off line, particularly on open roads and bridges. Hold the wheel firmly and watch for cyclists, motorcyclists and high-sided vehicles being blown sideways.</p>"),
 ("Sun glare", "<p>Use the sun visor and sunglasses, keep the windscreen clean, and slow down if you can't see.</p>"),
 ("Adjusting your driving", "<p>The key is to drive to the conditions: slower speed, bigger gaps, earlier and smoother braking, and lights when needed.</p>")]),

"driving-laws": dict(title="Driving laws and responsibilities", desc="UK speed limits, seat belts, phones, drink driving, insurance, MOT, learner rules and penalty points explained.",
 intro="This is general information. Rules can change, so check the official sources linked at the bottom of each topic before relying on it.",
 rel=["car-insurance", "adverse-weather", "how-to-drive"], sources=[("GOV.UK: Driving and transport", "https://www.gov.uk/browse/driving"), HC, ("GOV.UK: Speed limits", "https://www.gov.uk/speed-limits"), ("GOV.UK: Penalty points", "https://www.gov.uk/penalty-points-endorsements")],
 sections=[
 ("Speed limits", "<p>For cars, the limits are generally 30 mph in built-up areas with street lights (unless signed otherwise), 60 mph on single carriageways and 70 mph on dual carriageways and motorways. Always follow the signs, and remember that a limit is a maximum, not a target.</p>"),
 ("Seat belts", "<p>Drivers and passengers must wear a seat belt where one is fitted, unless exempt. The driver is responsible for making sure children under 14 are in the right restraint.</p>"),
 ("Mobile phones", "<p>It is illegal to hold and use a phone, sat nav or similar device while driving, including when stopped at traffic lights or in a queue. You can be prosecuted. Plan journeys before you go and keep your phone out of reach.</p>"),
 ("Drink and drug driving", "<p>The legal alcohol limit in England and Wales is 80 mg per 100 ml of blood (Scotland is lower). Alcohol affects judgement even below the limit. The safest approach is not to drink at all if you will drive. It is also illegal to drive with certain drugs above set limits, including some medicines, so check with your pharmacist.</p>"),
 ("Insurance, MOT and tax", ul("You must have at least third-party insurance to drive on a public road.", "Most cars need an MOT once they are three years old, then every year.", "Most vehicles must be taxed (VED). Check GOV.UK for the current rules.")),
 ("Learner driver requirements", "<p>You need a provisional licence and must display L plates (D plates in Wales). When practising outside lessons you must be supervised by someone who is at least 21 and has held a full licence for the type of car for at least three years, and the car must be insured for you to drive. Learner car drivers can use motorways only with an approved driving instructor in a car with dual controls.</p>"),
 ("Penalty points", "<p>Offences can bring penalty points. If you collect 12 or more in three years you can be disqualified. New drivers who get 6 or more within two years of passing have their licence revoked and must re-apply as a learner.</p>"),
 ("Pedestrians and cyclists", "<p>The Highway Code puts a higher level of responsibility on drivers of vehicles that can cause the greatest harm. Give way to pedestrians crossing a road you are turning into, and when overtaking cyclists leave at least 1.5 metres in speeds up to 30 mph, and more at higher speeds.</p>")]),

"car-insurance": dict(title="Car insurance and first-time drivers", desc="How car insurance works, the types of cover, what affects the price and why accuracy matters.",
 intro="You must be insured before you drive alone on a public road. This page explains the basics. We are not financial advisers and can't recommend a policy.",
 rel=["driving-laws"], sources=[("GOV.UK: Vehicle insurance", "https://www.gov.uk/vehicle-insurance"), ("MoneyHelper: Car insurance", "https://www.moneyhelper.org.uk/en/everyday-money/insurance/car-insurance")],
 sections=[
 ("Types of cover", ul("<strong>Third party:</strong> covers damage or injury you cause to others, not your own car.", "<strong>Third party, fire and theft:</strong> as above, plus your car if it is stolen or damaged by fire.", "<strong>Comprehensive:</strong> covers the above and damage to your own car, subject to the policy terms.")),
 ("What affects the price", "<p>Insurers consider many things, including your age, driving experience, where you live, your car, how you use it, your mileage and any claims or convictions. New drivers often pay more because they have less history.</p>"),
 ("No-claims bonus", "<p>A no-claims bonus is a discount for each year you drive without making a claim. Check how it works and whether it can be protected.</p>"),
 ("Telematics policies", "<p>These use a device or app to measure how you drive. They may suit some young drivers, but they can have conditions, such as limits on night driving. Read the terms first.</p>"),
 ("Be accurate and honest", "<p>Always give correct details. Wrong information can invalidate a policy or be treated as fraud. Don't name another person as the main driver if you are really the main driver ('fronting').</p>"),
 ("Learner insurance", "<p>If you practise in someone else's car, check it is insured for you as a learner.</p>")]),

"disabilities": dict(title="Driving with disabilities and additional needs", desc="Learning to drive with a disability or health condition: medical rules, adapted cars, and extra support.",
 intro="A disability or health condition does not always mean you can't drive. This is a general introduction. We can't assess whether you are fit to drive, and you should use official sources for medical rules.",
 rel=["driving-laws", "practical-test"], sources=[("GOV.UK: Health conditions and driving", "https://www.gov.uk/health-conditions-and-driving"), ("GOV.UK: Driving eyesight rules", "https://www.gov.uk/driving-eyesight-rules"), ("Driving Mobility", "https://www.drivingmobility.org.uk/")],
 sections=[
 ("Telling the DVLA", "<p>You must tell the DVLA about certain medical conditions and disabilities that may affect your driving. GOV.UK lists them. You must also meet the eyesight standard.</p>"),
 ("Adapted vehicles and controls", "<p>Many cars can be adapted, for example with hand controls, steering aids or automatic gearboxes. Specialist assessment centres can advise what suits you.</p>"),
 ("Extra support for the tests", "<p>Tell DVSA about any additional needs when you book. Adjustments may be available for the theory and practical tests, such as extra time or support.</p>"),
 ("Finding professional advice", "<p>Contact Driving Mobility or your doctor for an independent assessment. If you would like to talk to us about lessons, call or email. We can tell you what we can offer, but you may need a specialist for adapted vehicles.</p>")]),

"general-faqs": dict(title="General driving FAQs", desc="Answers to common questions about learning to drive, practising, building confidence and stalling.",
 intro="Quick answers to common questions from learners.", rel=["how-to-drive", "practical-test"], sources=[("GOV.UK: Learn to drive", "https://www.gov.uk/learn-to-drive-a-car")],
 sections=[("Common questions", qa(
  ("How old do I need to be to start learning?", "You can apply for a provisional licence from 15 years and 9 months, and start driving a car at 17 (or 16 if you get the enhanced rate of the mobility part of PIP). Check GOV.UK for current details."),
  ("Can I practise outside my lessons?", "Yes, if the car is insured for you, displays L plates, and you're supervised by someone at least 21 who has held a full licence for three years."),
  ("What if I stall?", "Everyone stalls while learning. Apply the handbrake if needed, put the car in neutral, restart, and prepare to move off again. In traffic, stay calm and use your hazard lights if it's a problem."),
  ("How can I build confidence?", "Practise regularly, start on quiet roads, and focus on one skill at a time. Tell your instructor what worries you."),
  ("What's the difference between manual and automatic licences?", "A manual licence lets you drive both. An automatic licence allows only automatic cars."),
  ("How do I get better at independent driving?", "Practise reading road signs and planning ahead. See our <a href='../independent-driving/'>independent driving guide</a>."),
  ("Should I do anything between lessons?", "Revise the Highway Code, watch for hazards as a passenger, and use our <a href='../show-me-tell-me/'>flashcards</a>.")))]),
}
