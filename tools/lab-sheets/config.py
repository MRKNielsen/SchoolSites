"""Per-lab settings for the Year 7 lab sheets (tools/lab-sheets/build.py).

Everything not set here is read from the experiment booklet source. Set a
field only where the booklet has nothing usable for a one-page sheet.

diagram: a list of (kind, value[, caption]):
  ('tikz', n)        the n-th tikzpicture in the exp file (1-based)
  ('macro', '\\x')    a macro the unit's preamble already defines
  ('new', '\\lsX')    a drawing in tools/lab-sheets/diagrams.tex
caption: shown under the diagram (default: the booklet's own figure caption).
"""

# Teaching order for 2027: S.S.S -> Particle -> Water -> Sep Tech -> Ecosystems -> Forces -> Space
UNITS = [
    ('science-skills',  'Science_Skills',  [1, 2, 3]),
    ('particle-model',  'Particle_Model',  [0, 1, 2, 3]),
    ('water-resources', 'Water_Resources', [1, 2]),
    ('separation',      'Separation',      [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ('bio-ecosystems',  'Ecosystems',      [1, 2, 3, 4, 5]),
    ('forces',          'Forces',          [1, 2, 3, 4, 5]),
    ('space',           'Space',           [1, 2]),
]

UNIT_NAMES = {   # footer name, used where a booklet's preamble has no \unitname
    'science-skills': 'Science Skills and Safety', 'particle-model': 'The Particle Model',
    'water-resources': 'Water Cycle and Resources', 'separation': 'Separation',
    'bio-ecosystems': 'Ecosystems', 'forces': 'Forces and Motion', 'space': 'Space',
}

LABS = {
    # ── Science Skills and Safety ──────────────────────────────────────────
    'science-skills/1': dict(
        equipment=['Ten numbered equipment stations, each with one piece of equipment and an instruction card',
                   'At the stations: beaker, conical flask, test tube, measuring cylinder, filter funnel, evaporating basin, tripod and gauze mat, Bunsen burner, thermometer, retort stand and clamp',
                   'Pencil and ruler'],
        diagram=[('new', r'\lsStations', 'Ten stations around the lab. Move to the next number when your teacher says.')]),
    'science-skills/2': dict(compact=True,
        diagram=[('new', r'\lsMassVolume', 'Station A: weigh on a tared balance. Station B: read at eye level, from the bottom of the meniscus.')]),
    'science-skills/3': dict(diagram=[('tikz', 2)]),
    # ── The Particle Model ─────────────────────────────────────────────────
    'particle-model/0': dict(diagram=[('tikz', 1, 'One end of the tile rests on two textbooks. Time the liquid from the start line to the finish line.')]),
    'particle-model/1': dict(compact=True, method_cols=True, diagram=[('tikz', 1)]),
    'particle-model/2': dict(diagram=[('tikz', 3)]),
    'particle-model/3': dict(diagram=[('tikz', 1, 'Hold the object on its thread, fully under water and clear of the bottom. Its volume is the rise in the water level.')]),
    # ── Water Cycle and Resources ──────────────────────────────────────────
    'water-resources/1': dict(diagram=[('tikz', 1)]),
    # The booklet's audit is done in class and lists no equipment of its own.
    'water-resources/2': dict(
        equipment=['Laptop or tablet with internet access', 'Your audit table', 'Calculator', 'Pen or pencil'],
        replace=[('Complete the building design checklist (your results table) from', 'Complete the building design checklist from')],
        widths=[0.48, 0.48],
        diagram=[('new', r'\lsRatingPlate', 'Search for the power rating, in watts (W). On a real device it is on a plate on the back or base.'),
                 ('tikz', 1, 'An energy rating label gives the energy used per year.')]),
    # ── Separation ─────────────────────────────────────────────────────────
    'separation/1': dict(diagram=[('new', r'\lsSolubilityRack', 'What to look for after stirring.')]),
    'separation/2': dict(
        diagram=[('new', r'\lsSugar', 'The same mass of sugar (4 g) in the same volume of water (100 mL) each time.')]),
    'separation/3': dict(diagram=[('tikz', 1, 'Evaporating the salt solution on a hot plate.')]),
    'separation/4': dict(
        method='checklist', compact=True,
        diagram=[('new', r'\lsEvapWeigh', 'Weigh each container with its water at the start and again at the end.')]),
    'separation/5': dict(diagram=[('tikz', 1)]),
    'separation/6': dict(diagram=[('tikz', 1)]),
    'separation/7': dict(
        diagram=[('new', r'\lsFiltration', 'Filtering the two mixtures.')]),
    'separation/8': dict(diagram=[('tikz', 1, 'The distillation set-up.')]),
    'separation/9': dict(compact=True, method_cols=True, widths=[0.27, 0.71], diagram=[('tikz', 1, 'Diagram 1: filtering the mixture.'),
                                  ('tikz', 2, 'Diagram 2: distilling the filtrate.')]),
    # ── Ecosystems ─────────────────────────────────────────────────────────
    'bio-ecosystems/1': dict(diagram=[('tikz', 2)]),
    'bio-ecosystems/2': dict(
        diagram=[('new', r'\lsLeaves', 'Eight numbered leaves, each a different kind.')]),
    'bio-ecosystems/3': dict(
        diagram=[('new', r'\lsQuadrat', 'Toss the quadrat gently over your shoulder, then search inside it.')]),
    'bio-ecosystems/4': dict(diagram=[('tikz', 1)]),
    'bio-ecosystems/5': dict(
        safety='Drop the fox cards gently from 30\\,cm; never throw them. Keep the squares on the desk, and pick up any that fall so nobody slips.',
        diagram=[('new', r'\lsRabbitFox', 'Drop each fox card onto the field from 30 cm. Every rabbit it touches is eaten.')]),
    # ── Forces ─────────────────────────────────────────────────────────────
    'forces/1': dict(
        method='workstations', compact=True, method_cols=True,
        diagram=[('new', r'\lsWorkstations', 'Five workstations. Your group moves on when your teacher says.')]),
    'forces/2': dict(diagram=[('macro', r'\diagExpTwoSetup')]),
    'forces/3': dict(diagram=[('macro', r'\diagBounceSetup')]),
    'forces/4': dict(diagram=[('macro', r'\diagExpFourSetup')]),
    'forces/5': dict(diagram=[('macro', r'\diagMotionSensorSetup')]),
    # ── Space ──────────────────────────────────────────────────────────────
    'space/1': dict(diagram=[('tikz', 2)]),
    'space/2': dict(
        diagram=[('new', r'\lsCraterDrop', 'Drop the marble beside an upright metre ruler; measure each crater rim to rim.')]),
}

# Forces Experiment 1: the booklet's workstation steps are questions to answer;
# these are the same steps written as things to do.
FORCES1_METHOD = [
    ('Workstation A --- Pushing forces', [
        'Roll the table tennis ball towards you and blow on it through your own straw.',
        'Blow on it while it rolls away from you, and while it rolls across in front of you.',
        'Play blowball in groups of four, two in each team, each with your own straw.']),
    ('Workstation B --- Gravitational forces', [
        'Cut out a piece of paper the size of the coin.',
        'Hold the paper and the coin at the same height and drop them at the same time.',
        'Roll the paper into a ball, and drop it and the coin again.']),
    ('Workstation C --- Electrostatic forces', [
        'Tear a piece of paper into small bits. Rub the plastic rod briskly on the woollen cloth and bring it near the paper.',
        'Rub the rod again and hold it near a weak stream of running water.']),
    ('Workstation D --- Magnetic forces', [
        'Hold one magnet in each hand and slowly bring the end of one close to the end of the other.',
        'Repeat, using the other end of one of the magnets.']),
    ('Workstation E --- Buoyancy forces', [
        'Push a table tennis ball to the bottom of the water and let it go.',
        'Do the same with each of the other balls.']),
]
