HERO = 'Reading designs is half the skill; the other half is producing one under pressure, as you would in a design review or an interview. This closing part gives a repeatable method drawn from the six systems, works through two exercises in full (a smart parking agent and a multi-agent assistant for hospital diagnosis), and ends with a review checklist you can apply to any agent design.'
CAV = 'The exercises and answers are our own worked examples, not from any paper or course. The hospital exercise is a design study: real clinical systems need regulatory approval and clinician oversight.'

sec('method', 'A method in six questions', P(
 'Every design in this series answers the same six questions, whether or not the authors spelled them out.') +
 TBL(['Question', 'What the six systems teach'], [
  ['1. What is the goal, and how is success measured?', 'MACRS: target item found; Eureka: a fitness function the generator cannot edit'],
  ['2. What does the agent perceive?', 'WebVoyager: marked screenshots plus text; OpenClaw: messages from many channels'],
  ['3. What can it do, and what can it never do?', 'OpenClaw: tool policy per session; ChainBuddy: only build editable nodes'],
  ['4. How does it plan, and who decides?', 'MACRS: proposers and a planner; ChainBuddy: planner, then task agents'],
  ['5. How does it check and improve its own work?', 'MuLan: a checker after every step; Eureka: reflection between batches'],
  ['6. Where do people come in?', 'ChainBuddy: clarifying questions; MuLan: edits mid-way; Eureka: feedback in words']]) + MAP)

sec('parking', 'Exercise 1: a smart parking agent', P(
 '<b>The brief.</b> A city wants an agent that helps drivers find and pay for parking, and helps the city adjust prices so streets are not overfull. Sensors report which bays are free; there is a payment system and an app.',
 '<b>A worked answer.</b> Start with the goal: two goals, really, which pull against each other (each driver wants the nearest cheap space; the city wants occupancy around a target and less circling). So split the system. A <i>driver assistant</i> plans a route to a likely-free bay, reserves it where allowed, and pays, and it should ask before paying anything unusual. A separate <i>pricing agent</i> proposes price changes per street from occupancy data, but a person approves them and they change only at set times, because prices that move every minute feel unfair.',
 'Perception is noisy sensors, so the driver assistant should predict availability on arrival, not report availability now, and re-plan if the bay is taken (a step-by-step check, as in MuLan). Tools: maps, the sensor feed, reservations, payment with a per-session limit. Never: change prices on its own, or share a driver’s location history. Measure: time to park, circling distance, occupancy near target, complaints. Start with the driver assistant on a few streets, measure, then add pricing suggestions.') +
 YT('what is the riskiest part of this design?', 'The pricing agent. It affects everyone, it can be gamed, and mistakes are political. That is why it only proposes and a person decides, on a schedule.'))

sec('hospital', 'Exercise 2: an AI hospital assistant for diagnosis', P(
 '<b>The brief.</b> Design a multi-agent system that helps doctors in a hospital reach a diagnosis faster, and gets better over time.',
 '<b>A worked answer.</b> Begin with who decides: the doctor, always. The system’s job is to prepare, suggest and check, never to diagnose on its own. A <i>history agent</i> summarises the record and the interview notes; specialist <i>reviewer agents</i> (for example cardiology, infection, medication interactions) each propose possible diagnoses with the evidence for and against; a <i>planner</i> combines them into a short ranked list and suggests the one or two tests that would best tell the top options apart (the propose-then-select pattern from MACRS). A <i>safety checker</i> flags allergies, interactions and red-flag symptoms before anything is shown.',
 'Perception is the record, notes, labs and images (through approved tools). The system can read the record and draft orders; it can never place an order, prescribe or message a patient. Improvement is the dangerous word in the brief: the system must not rewrite itself from its own outcomes. Instead, cases where the final diagnosis differed from its top suggestion go into a review set; clinicians label them; changes to prompts or tools are tested on a fixed evaluation set and approved before release, the bounded self-improvement idea from Eureka’s separate fitness measure. Measure accuracy of the top-3 list on reviewed cases, time to diagnosis, tests avoided, and alerts that turned out to be wrong.') +
 YT('why several reviewer agents rather than one strong model?', 'Not because one model cannot know cardiology and infection. It is to force different hypotheses into the open and make disagreement visible, so the doctor sees the alternatives instead of one confident answer. Whether it beats a single model is something to test, not assume.'))

sec('checklist', 'The design review checklist', TBL(['Area', 'Ask'], [
 ['Goal', 'Is success measurable, and is the measure separate from what the agent optimises?'],
 ['Scope', 'What will it never do? Is that enforced in code and credentials, not only the prompt?'],
 ['Perception', 'What does it see, how noisy is it, and what happens when it is wrong?'],
 ['Planning', 'Who proposes and who decides? Could a simpler workflow do the job?'],
 ['Checking', 'Where are the step-level checks? What triggers a retry, and how many?'],
 ['People', 'Where can a person clarify, approve, correct or stop it?'],
 ['Security', 'Which inputs are untrusted? Which tools are irreversible?'],
 ['Cost', 'How many model calls per task? What happens at ten times the volume?'],
 ['Evaluation', 'Is there a test set, a judge checked against people, and a release gate?'],
 ['Learning', 'If it improves over time, what is fixed, who approves changes, and how is it rolled back?']]) +
 P('For a full build that follows this checklist end to end, read ' + L('capstone-build-one-agent', 'Six Weeks at Hearth &amp; Co') + '.'))

sec('next', 'Where to go next', P('Each system in this series has a deeper companion on the site: ' + L('multi-agent-map', 'multi-agent patterns') + ' (MACRS, the hospital), ' + L('computer-use-map', 'computer-use agents') + ' (WebVoyager), ' + L('agentic-builders-compared', 'agent builders') + ' (ChainBuddy), ' + L('agent-identity-permissions', 'identity and permissions') + ' (OpenClaw) and ' + L('eval-agent-testset', 'Eval Your Own Agent') + ' (the checklist’s evaluation rows).'))

sec('sources', 'Sources', P('The six earlier parts of this series and their papers. The exercises are our own.'))
