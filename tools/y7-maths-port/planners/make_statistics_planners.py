#!/usr/bin/env python3
"""Write the two Statistics and Data unit plans (Dec 2026):

  year7-mathematics/statistics/planner-data.json      the standard plan (George's Units 1-5
        planner, Statistics section), 17 lessons
  year7-mathematics/statistics/planner-ace-data.json  the ACE (above-level) class: every
        at-level idea, faster, with AL1-AL6 woven in, 17 lessons

Then `node tools/build-planners.js statistics` writes planner.html and planner-ace.html.
Run from the repo root: python3 tools/y7-maths-port/planners/make_statistics_planners.py
"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
OUT = os.path.join(ROOT, 'year7-mathematics', 'statistics')

WB = '../booklet/Statistics_and_Data_Workbook_Yr7.pdf'
AB = '../booklet/Statistics_and_Data_Above_Level_Yr7.pdf'

DESC = {
 'VC2M7ST01': 'acquire data sets for discrete and continuous numerical variables and calculate the range, median, mean and mode; make and justify decisions about which measures of central tendency provide useful insights into the nature of the distribution of data',
 'VC2M7ST02': 'create different types of displays of numerical data, including dot plots and stem-and-leaf plots, using software where appropriate; describe and compare the distribution of data, commenting on the shape, centre and spread including outliers and determining the range, median, mean and mode',
 'VC2M7ST03': 'plan and conduct statistical investigations for issues involving discrete and continuous numerical data, and data collected from primary and secondary sources; analyse and interpret distributions of data and report findings in terms of shape and summary statistics',
 # above level (Levels 8-9)
 'VC2M8ST01': 'distinguish between a population and a sample, and investigate techniques for data collection including census, sampling, experiment and observation, and explain the practicalities and implications of obtaining data through these techniques',
 'VC2M8ST02': 'analyse and report on the distribution of data from primary and secondary sources using random and non-random sampling techniques',
 'VC2M8ST03': 'compare variations in distributions and proportions obtained from random samples of the same size drawn from a population and recognise the effect of sample size on this variation',
 'VC2M8ST04': 'plan and conduct statistical investigations involving samples of a population; use ethical and fair methods to make inferences about the population and report findings, acknowledging uncertainty',
 'VC2M9ST01': 'analyse reports of surveys in digital media and elsewhere for information on how data was obtained around everyday questions and issues involving at least one numerical and at least one categorical variable, to estimate population means and medians',
 'VC2M9ST02': 'analyse how different sampling methods, and different samples using the same method, can affect the results of surveys and how choice of representation can be used to support a particular point of view',
 'VC2M9ST03': 'represent the distribution of multiple data sets for numerical variables using comparative representations such as back-to-back stem-and-leaf plots and histograms; describe data, using terms including ‘skewed’, ‘symmetric’ and ‘bi-modal’; compare data distributions using mean, median and range to describe and interpret numerical data sets with consideration of centre, spread and shape, and the effect of outliers on these measures',
 'VC2M10ST01': 'compare data distributions for continuous numerical variables using quartiles and interquartile range and appropriate data displays including boxplots, histograms and dot plots; discuss the shapes of these distributions in terms of centre, spread, shape and outliers in the context of the data',
 'VC2M9ST04': 'choose appropriate forms of display or visualisation for a given type of data; justify selections and interpret displays for a given context',
}
AT = ['VC2M7ST01', 'VC2M7ST02', 'VC2M7ST03']
ABOVE = ['VC2M8ST01', 'VC2M8ST02', 'VC2M8ST03', 'VC2M8ST04', 'VC2M9ST01', 'VC2M9ST02', 'VC2M9ST03', 'VC2M9ST04', 'VC2M10ST01']

def wb(a, b): return '[Workbook pp. %d–%d](%s#page=%d)' % (a, b, WB, a)
def ab(a, b): return '[Above-level workbook pp. %d–%d](%s#page=%d)' % (a, b, AB, a)
def tb(ex, pg): return 'Cambridge Essential Mathematics 7, **Exercise %s** from p. %d (Mild / Medium / Spicy on the deck’s You Do slide)' % (ex, pg)
def deck(href, label): return '[%s](%s) slides' % (label, href)
STD_REVIEW = 'Warm-up on mini-whiteboards; hinge question before the We Do; exit ticket'
INV = 'Mathspace *Investigation: Statistical Investigations*'

# ---------------------------------------------------------------- at-level lessons (shared)
L = {}
def lesson(key, **kw): L[key] = kw

lesson('8A', title='Collecting & classifying data', codes=['VC2M7ST01', 'VC2M7ST03'],
  li=['Classify a variable as **categorical** or **numerical**, and numerical data as **discrete** or **continuous**.', 'Tell a **primary** source from a **secondary** source.', 'Choose a **census**, **sample** or **observation** to collect data.'],
  sc=['I can say eye colour is categorical, number of TVs is discrete and height is continuous, and pick the best way to collect some data.'],
  explicit=[deck('8A_Collecting_and_Classifying_Data_Slides.html', '8A · Collecting & classifying data')],
  guided=[wb(4, 9), tb('8A', 517), 'Cambridge data types extension questions; frequency tables from class data', 'Mathspace Topic 02 · Types of data; 17.01, 17.02'],
  review=[STD_REVIEW])
lesson('8B', title='Summarising data: mean, median, mode & range', codes=['VC2M7ST01'],
  li=['Find the **range**, **mean**, **mode** and **median** of a data set.', 'Find the median of an odd and an even number of values.'],
  sc=['I can find the range, mean and mode of a list, and the median of 3, 7, 8, 12 (7.5).'],
  explicit=[deck('8B_Summarising_Data_Numerically_Slides.html', '8B · Summarising data numerically') + ' (Examples 1–4)'],
  guided=[wb(10, 15), tb('8B', 523) + ' — questions 1–6', 'Averages and Ranges worksheet (Strengthen)', 'Mathspace Topic 02 · Measures of centre; 17.03'],
  review=[STD_REVIEW])
lesson('8B2', title='Outliers & choosing the best measure', codes=['VC2M7ST01', 'VC2M7ST02'],
  li=['Identify an **outlier** and describe its effect on the mean, median and range.', 'Decide whether the **mean** or **median** best describes a data set, and justify it.'],
  sc=['I can show an outlier pulls the mean but barely moves the median, and say which measure a report should use.'],
  explicit=['The outlier examples of the [8B slides](8B_Summarising_Data_Numerically_Slides.html), then a mini-lesson on choosing mean or median'],
  guided=[tb('8B', 523) + ' — Problem-solving and Reasoning rows', 'Mean, Median and Mode challenge', 'Outliers lesson activities', 'Mathspace 17.04'],
  review=['Mini-whiteboards: “which measure would you report?”', 'Exit ticket'])
lesson('8B3', title='Spread: quartiles, the IQR & fences for outliers', codes=['VC2M7ST01', 'VC2M7ST02'],
  li=['Find the **quartiles** and the **interquartile range (IQR)** of a data set.', 'Use the **lower and upper fences** (Q1 − 1.5 × IQR, Q3 + 1.5 × IQR) to test for an outlier.'],
  sc=['I can find Q1, Q3 and the IQR of an ordered list and decide whether a value is an outlier.'],
  explicit=['Teacher-led on the board, from the faculty planner’s outliers and IQR notes (no deck yet)'],
  guided=['IQR worksheet', 'Averages and Ranges worksheet (Extend)'],
  review=['Exit ticket: the IQR and fences of a short list'])
lesson('8C', title='Dot plots & column graphs', codes=['VC2M7ST02'],
  li=['Interpret a **dot plot**: count, mode, range, median and outliers.', 'Construct a **column graph** with a sensible scale, and read values from it.'],
  sc=['I can read a dot plot and find its mode and outlier, and draw a column graph with labelled axes.'],
  explicit=[deck('8C_Column_Graphs_and_Dot_Plots_Slides.html', '8C · Column graphs & dot plots')],
  guided=[wb(16, 21), tb('8C', 530), 'Cambridge column graphs worksheet; Bar charts & averages codebreaker', 'Mathspace 17.05'],
  review=[STD_REVIEW])
lesson('8D', title='Line graphs', codes=['VC2M7ST02'],
  li=['Draw a **line graph** from a table with an even scale.', 'Estimate values between points and describe **trends**.'],
  sc=['I can plot (time, value) points, join them, and describe rising, falling and flat parts.'],
  explicit=[deck('8D_Line_Graphs_Slides.html', '8D · Line graphs')],
  guided=[wb(22, 27), tb('8D', 538), 'Comparisons using columns worksheet; Decay curves activity'],
  review=[STD_REVIEW])
lesson('8E', title='Stem-and-leaf plots', codes=['VC2M7ST02'],
  li=['Read and create a **stem-and-leaf plot** with a key.', 'Find the **range** and **median** from it.'],
  sc=['I can turn 2 | 5 into 25, build an ordered stem-and-leaf plot and read its median.'],
  explicit=[deck('8E_Stem_and_Leaf_Plots_Slides.html', '8E · Stem-and-leaf plots')],
  guided=[wb(28, 34), tb('8E', 545) + ' — questions 1–6', 'Stem-and-leaf worksheet', 'Mathspace Topic 03; 17.06'],
  review=[STD_REVIEW])
lesson('8E2', title='Statistics from stem-and-leaf plots, and shape', codes=['VC2M7ST02', 'VC2M7ST01'],
  li=['Find the mean, median, mode and range from a stem-and-leaf plot.', 'Describe the **shape** of a distribution (symmetric or skewed) and link a stem plot to a **histogram**.'],
  sc=['I can summarise a stem-and-leaf plot and say whether it is symmetric or skewed.'],
  explicit=['The last examples of the [8E slides](8E_Stem_and_Leaf_Plots_Slides.html); turn a stem plot sideways to show a histogram'],
  guided=[tb('8E', 545) + ' — Problem-solving and Reasoning rows', 'Stem-and-leaf worksheet (statistics)'],
  review=['Mini-whiteboards: shape of three stem plots', 'Exit ticket'])
lesson('8F', title='Sector graphs & divided bar graphs', codes=['VC2M7ST02'],
  li=['Work out each **sector angle** (fraction × 360°) and draw a **sector graph**.', 'Draw a **divided bar graph**, and read a proportion back from either graph.'],
  sc=['I can turn 2 out of 10 into a 72° sector and show the same data as a divided bar.'],
  explicit=[deck('8F_Sector_Graphs_and_Divided_Bar_Graphs_Slides.html', '8F · Sector graphs & divided bar graphs')],
  guided=[wb(35, 40), tb('8F', 552), 'Pie chart codebreaker', 'Mathspace 17.07'],
  review=[STD_REVIEW])
lesson('CMP', title='Comparing data & choosing a display', codes=['VC2M7ST02', 'VC2M7ST03'],
  li=['Choose a suitable display for a type of data and justify it.', 'Compare two data sets using centre, spread and shape.'],
  sc=['I can say why a stem-and-leaf plot suits test scores and a column graph suits favourite sports, and compare two groups in a sentence.'],
  explicit=['Card sort: match data sets to displays; compare two classes’ results with dot plots'],
  guided=['Comparisons using columns worksheet (remaining questions)', 'Cambridge Chapter 8 Problems and challenges'],
  review=['Exit ticket: choose and justify a display'])
lesson('INV', title='The statistical investigation cycle', codes=['VC2M7ST03'],
  li=['Describe the steps of a **statistical investigation**: pose a question, collect, analyse, interpret and report.', 'Write a good **statistical question** and plan how to collect the data.'],
  sc=['I can turn a topic into a question that numerical data can answer, and plan a fair way to collect it.'],
  explicit=['Model a small class investigation from question to one-paragraph report'],
  guided=[INV + ' (practice)', 'Mini-investigation in pairs with class data'],
  review=['Exit ticket: improve a weak statistical question'])
lesson('REV', title='Statistics review', codes=['VC2M7ST01', 'VC2M7ST02', 'VC2M7ST03'],
  li=['Review every Statistics lesson: data types, summary statistics, displays and investigations.'],
  sc=['I can answer the unit review questions and fix my own errors from the answers.'],
  explicit=['Short reteach of the most-missed hinge questions'],
  guided=['[Statistics review](%s#page=41), workbook pp. 41–42' % WB, '[CAT review](%s#page=43), workbook pp. 43–46' % WB],
  review=['Self-check against the teacher copy; note gaps before CAT 2'])
def CAT(k, title, li, guided):
    return dict(title='CAT 2 — Data and Statistics investigation: ' + title, cat=True, codes=['VC2M7ST01', 'VC2M7ST02', 'VC2M7ST03'],
                li=li, sc=['I can follow the task instructions and show every step of my investigation.'],
                explicit=[], guided=guided + ['Task sheet and marking rubric are staff-only and not on this site'], review=['CAT 2 (Term 2 Week 2)'])
L['CAT1'] = CAT(1, 'question & plan', ['Pose a statistical question and plan how to collect the data.'], [INV])
L['CAT2'] = CAT(2, 'collect & analyse', ['Collect and organise the data; calculate summary statistics and draw displays.'], [])
L['CAT3'] = CAT(3, 'interpret & report', ['Interpret the results in terms of shape and summary statistics, and write the report.'], [])
L['WRAP'] = dict(title='CAT 2 completion & unit reflection', codes=['VC2M7ST03'],
  li=['Finish and submit the investigation; reflect on what the data showed.'], sc=['I can say what my investigation found and one way to improve it.'],
  explicit=[], guided=['Students who have submitted: Cambridge Chapter 8 Problems and challenges'], review=['Unit reflection'])

# ---------------------------------------------------------------- above-level lessons (ACE)
def al(code, href, title, codes, li, sc, pages, extra=None):
    return dict(title=title, above=True, codes=codes, li=li, sc=sc,
                explicit=[deck(href, '%s · %s' % (code, title))],
                guided=[ab(*pages) + ': worked examples, then Fluency 1–8, Problem solving 9–12, Reasoning 13–15'] + (extra or []),
                review=[STD_REVIEW, 'Booklet practice checked against the teacher copy'])
A = {
 'AL1': al('AL1', 'AL1_Samples_Populations_and_Bias_Slides.html', 'Samples, populations & bias', ['VC2M8ST01'],
           ['Tell a **population** from a **sample**, and say when a census is practical.', 'Spot **bias** in how a sample is chosen or how a question is asked.'],
           ['I can say why a survey at a gym is biased and rewrite a leading question fairly.'], (4, 12)),
 'AL2': al('AL2', 'AL2_Comparing_Data_Sets_Slides.html', 'Comparing data sets', ['VC2M8ST03', 'VC2M9ST03'],
           ['Draw a **back-to-back stem-and-leaf plot**.', 'Compare two groups by **centre**, **spread** and **shape**.'],
           ['I can say which of two teams scored higher and which was more consistent, using the median and range.'], (13, 21)),
 'AL3': al('AL3', 'AL3_Sampling_Methods_Slides.html', 'Sampling methods', ['VC2M8ST01', 'VC2M8ST02'],
           ['Describe **simple random**, **systematic** and **stratified** sampling, and work out a stratified sample.', 'Explain how **convenience** and **voluntary** samples can be biased.'],
           ['I can split a sample of 30 in proportion to 240, 200 and 160 students, and say why an online poll is not representative.'], (22, 29)),
 'AL4': al('AL4', 'AL4_Samples_Populations_and_Variation_Slides.html', 'Samples, populations & variation', ['VC2M8ST03', 'VC2M8ST04'],
           ['Compare **proportions** from random samples and explain the effect of **sample size**.', 'Use samples to **estimate** a population, acknowledging uncertainty.'],
           ['I can combine five samples to estimate that 30% of students walk to school, and say which results came from larger samples.'], (30, 37)),
 'AL5': al('AL5', 'AL5_Histograms_and_the_Shape_of_Data_Slides.html', 'Histograms & the shape of data', ['VC2M9ST03', 'VC2M9ST04'],
           ['Read and draw a **histogram** from a grouped frequency table.', 'Describe a distribution as **symmetric**, **skewed** or **bi-modal**, and explain how skew affects the mean and median.'],
           ['I can find the modal class, name the shape from the tail, and say why the median suits skewed data.'], (38, 45)),
 'AL6': al('AL6', 'AL6_Misleading_Graphs_and_Choosing_Displays_Slides.html', 'Misleading graphs & choosing displays', ['VC2M9ST02', 'VC2M9ST04', 'VC2M9ST01'],
           ['Choose and justify a display for a type of data.', 'Spot **truncated axes**, scaled pictures and cherry-picked data, and question how a survey’s data was obtained.'],
           ['I can work out the real percentage change behind a truncated graph and list questions to ask about a survey in the media.'], (46, 53)),
 'AL7': al('AL7', 'AL7_Box_Plots_and_the_Five_Number_Summary_Slides.html', 'Box plots & the five-number summary', ['VC2M10ST01', 'VC2M9ST03'],
           ['Find the **five-number summary** and draw a **box plot**, showing outliers beyond the fences.', 'Compare data sets with **parallel box plots** (median, IQR and range).'],
           ['I can draw the box plot of 2, 10, 11, …, 30 with 2 and 30 as outliers, and compare two classes from their box plots.'], (54, 61)),
}

def merge(title, items, li, sc, extra_guided=None, above=False):
    """one ACE lesson that takes two lessons (at-level or above-level) together"""
    codes = []
    for l in items:
        codes += [c for c in l['codes'] if c not in codes]
    d = dict(title=title, codes=codes, li=li, sc=sc, explicit=[x for l in items for x in l['explicit']],
             guided=[x for l in items for x in l['guided'][:2]] + (extra_guided or []),
             review=[STD_REVIEW] + (['Booklet practice checked against the teacher copy'] if above else []))
    if above: d['above'] = True
    return d

# 2027 course outline: Statistics & Data is Term 1 Weeks 7-9 and Term 2 Weeks 1-2, CAT 2 in
# Term 2 Week 2; at most 4 lessons a week. Labour Day (Mon 8 Mar), the Wednesday and Thursday
# PTSC days and Good Friday each take a day, so Weeks 7-9 are planned as 3-lesson weeks.
WEEKS = {7: '7 (T1) · from 8 Mar', 8: '8 (T1) · from 15 Mar', 9: '9 (T1) · from 22 Mar', 21: '1 (T2) · from 12 Apr', 22: '2 (T2) · from 19 Apr'}
WEEKLIST = [7] * 3 + [8] * 3 + [9] * 3 + [21] * 4 + [22] * 4

def number(ls):
    assert len(ls) == len(WEEKLIST), (len(ls), 'lessons: the 2027 outline has room for', len(WEEKLIST))
    out = []
    for i, (l, wk) in enumerate(zip(ls, WEEKLIST), 1):
        l = dict(l); l['n'] = str(i); l['wk'] = WEEKS[wk]; out.append(l)
    return out

L['CREV'] = dict(L['REV'], title='CAT review', li=['Practise CAT-style questions across the unit and plan the investigation write-up.'],
  sc=['I can answer the CAT review questions and know which lessons to revisit.'],
  guided=['[CAT review](%s#page=43), workbook pp. 43–46' % WB, 'Cambridge Chapter 8 review questions'])
L['REV'] = dict(L['REV'], guided=['[Statistics review](%s#page=41), workbook pp. 41–42' % WB, 'Cambridge Chapter 8 multiple-choice and short-answer review'])

STD = number([L[k] for k in ['8A', '8B', '8B2', '8B3', '8C', '8D', '8E', '8E2', '8F', 'CMP', 'INV', 'REV', 'CREV', 'CAT1', 'CAT2', 'CAT3', 'WRAP']])

ACE_LIST = [
 merge('Collecting data: types, populations & samples', [L['8A'], A['AL1']],
       li=['Classify data as **categorical**, **discrete** or **continuous**, and tell primary from secondary sources.', 'Tell a **population** from a **sample**, and spot **bias** in how data is collected.'],
       sc=['I can classify any variable, and say why a survey at a gym is a biased sample.'], above=True),
 A['AL3'],
 merge('Mean, median, mode & range, and outliers', [L['8B'], L['8B2']],
       li=['Find the **range**, **mean**, **mode** and **median** quickly, including for an even number of values.', 'Describe the effect of an **outlier** and choose the best measure of centre.'],
       sc=['I can find all four statistics of a list and justify reporting the median when there is an outlier.']),
 L['8B3'],
 A['AL7'],
 A['AL4'],
 merge('Displays: dot plots, column graphs & line graphs', [L['8C'], L['8D']],
       li=['Interpret **dot plots** and construct **column graphs** with a sensible scale.', 'Draw **line graphs** and describe trends.'],
       sc=['I can read a dot plot’s mode and outlier, draw a labelled column graph and describe a trend.']),
 merge('Stem-and-leaf plots and the statistics they show', [L['8E'], L['8E2']],
       li=['Build an ordered **stem-and-leaf plot** with a key.', 'Find summary statistics from it and describe its **shape**.'],
       sc=['I can build a stem-and-leaf plot, read its median and range, and say whether it is skewed.']),
 A['AL2'],
 A['AL5'],
 L['8F'],
 A['AL6'],
 dict(L['INV'], title='Statistical investigations with a sample', codes=['VC2M7ST03', 'VC2M8ST04'],
      li=L['INV']['li'] + ['Choose a **random sample** for the investigation and report findings as **estimates**.'],
      sc=['I can plan an investigation with a fair sample and say how certain my conclusion is.']),
 dict(L['REV'], title='Statistics review & CAT review', guided=L['REV']['guided'] + ['[CAT review](%s#page=43), workbook pp. 43–46' % WB, 'Above-level booklet: any unfinished Reasoning questions (13–15) from AL1–AL7']),
 dict(L['CAT1'], guided=[INV, 'Same CAT 2 as the other Year 7 classes; ACE students can use a random sample and report with uncertainty']),
 L['CAT2'],
 dict(L['CAT3'], title='CAT 2 — Data and Statistics investigation: interpret, report & submit',
      li=['Interpret the results in terms of shape and summary statistics (box plots welcome), and write and submit the report.']),
]
ACE = number(ACE_LIST)

COMMON = dict(theme='theme-maths', accent='24576F', back='./', backLabel='Back to Statistics and Data', curricDots=True,
  achievement=[dict(strand='Statistics', text='Students plan and conduct statistical investigations involving discrete and continuous numerical data, using appropriate displays. They interpret data in terms of the shape of distribution and summary statistics, identifying possible outliers. They decide which measure of central tendency is most suitable and explain their reasoning.')],
  prepare=['Collect a class data set in Lesson 1 (heights, travel times, reaction times) and reuse it across the unit.',
           'Every deck opens with a five-question warm-up on the lesson before; book computers or laptops for the CAT 2 lessons.'],
  review=['Hinge question in every deck before independent work; exit ticket at the end of every lesson.',
          '[Statistics review](%s#page=41) and [CAT review](%s#page=43) in the workbook.' % (WB, WB)],
  diff=['Every worked example is revealed one step at a time; the workbook repeats each I Do with We Do working space.',
        'Textbook levels Mild / Medium / Spicy on each You Do slide: start at Mild and push up.',
        'Graphing lessons: provide pre-drawn axes for students who need them; extend with software (Desmos, a spreadsheet).'],
  print=[dict(text='Student workbook — Statistics and Data (A4, 46 pp.)', href=WB),
         dict(text='Workbook page with every lesson’s pages', href='workbook.html')],
)

std = dict(COMMON, slug='statistics', unit='Statistics and Data',
  length='2027 · Term 1 Weeks 7–9 and Term 2 Weeks 1–2 · 17 lessons, at most 4 a week · CAT 2 (Data and Statistics investigation) in Term 2 Week 2',
  description='Students classify and collect data, summarise it with the mean, median, mode and range, judge the effect of outliers and choose the best measure of centre, then display numerical data with dot plots, column and line graphs, stem-and-leaf plots and sector graphs. The unit ends with a statistical investigation, CAT 2. The plan follows the faculty’s Units 1–5 planner; every lesson has a slide deck or a teacher-led activity and workbook pages.',
  descriptors=[dict(code=c, text=DESC[c]) for c in AT],
  extension=['The [ACE plan](planner-ace.html) weaves the Level 8–9 above-level decks into this unit for the above-level class.',
             'The above-level decks (AL1–AL7) and the [above-level workbook](%s) for individual students working beyond Year 7; Spicy textbook questions.' % AB],
  notes=['This is the **standard plan**, following the Statistics section of George’s Units 1–5 planner. The [ACE plan](planner-ace.html) covers the same at-level content with the above-level material woven in.',
         'Dated to the **2027 course outline**. Labour Day (Mon 8 Mar), the Week 8 Wednesday and Week 9 Thursday PTSC days and Good Friday (26 Mar) each take a day, so Weeks 7–9 are planned as 3-lesson weeks. If your class keeps a fourth lesson, use it for the Comparing data lesson (10) before the holidays.',
         'Lesson 4 (quartiles, IQR and fences) comes from the planner’s outliers notes; it has no slide deck or workbook pages yet.',
         'The CAT 2 lessons (14–17) follow the faculty planner’s three investigation lessons, with one more for the final report; check the timing against the CAT 2 task sheet.'],
  lessons=STD)

ace = dict(COMMON, slug='statistics-ace', unit='Statistics and Data — ACE (above level)',
  length='2027 · Term 1 Weeks 7–9 and Term 2 Weeks 1–2 · 17 lessons, the same as the standard plan · CAT 2 in Term 2 Week 2',
  description='The ACE class learns every at-level idea of Statistics and Data at a faster pace (several pairs of at-level lessons are taken together), with seven above-level lessons woven in straight after the at-level idea they extend: populations, samples and bias with data collection, sampling methods after the measures of centre, box plots straight after the IQR and fences, sample variation after that, back-to-back stem plots and histograms after stem-and-leaf plots, and misleading graphs after sector graphs. Students sit the same CAT 2 investigation as every Year 7 class, using a random sample.',
  descriptors=[dict(code=c, text=DESC[c]) for c in AT] + [dict(code=c, text='(Level %s) %s' % (c[4:-4], DESC[c]), above=True) for c in ABOVE],
  descColumns=True,
  extension=['Reasoning questions 13–15 in every above-level booklet lesson; the Spicy textbook columns.',
             'Box plots of the class’s own data (spreadsheet or Desmos) for students who finish AL7 early.'],
  notes=['This is the **ACE plan**. Lessons tagged *Above level* use the above-level decks (AL1–AL7) and the [above-level workbook](%s); untagged lessons are the at-level decks and the student workbook, the same as the [standard plan](planner.html).' % AB,
         'Combined lessons (1, 3, 7 and 8) take two lessons in one: teach the worked examples of both, and set the We Do and textbook questions at Medium/Spicy.',
         'Dated to the **2027 course outline**: Weeks 7–9 are planned as 3-lesson weeks (Labour Day, the PTSC days and Good Friday). CAT 2 has three lessons in this plan (15–17), one fewer than the standard plan, to make room for AL7 (box plots). If a lesson is lost, set Lesson 9 (comparing data sets) as booklet work.',
         'AL1 and AL2 are Level 7 extension decks that teach Level 8–9 ideas; their textbook slides are now *Booklet practice* in the above-level workbook.'],
  print=COMMON['print'] + [dict(text='Above-level workbook — Statistics and Data (A4, 61 pp.)', href=AB)],
  lessons=ACE)

for name, data in (('planner-data.json', std), ('planner-ace-data.json', ace)):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=1); f.write('\n')
    print(name, len(data['lessons']), 'lessons')
