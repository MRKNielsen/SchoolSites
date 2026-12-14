/* =========================================================================
   Strand library — Victorian Curriculum 2.0 Mathematics, Level 8
   (used by tools/rubric-builder.html: Strands → "Choose from a library")

   A shared, reviewed set of rubric strands. A teacher ticks the ones an
   assessment covers and the builder copies them into the rubric, so every
   Year 8 Mathematics rubric describes a skill in the same words and a
   student's band on one strand can be compared across tasks.

   Rules every strand here follows (tools/test-rubric-builder.js checks them):
   - One strand per discrete skill family. A content description that
     bundles separate skills (VC2M8A01, VC2M8A02, VC2M8N04) is split.
   - Each band names ONE skill, in a progression: band 1 the Level 7 skill
     it builds on, bands 2–3 Level 8 (band 3 the harder case), band 4 the
     Level 9 skill it leads to. `level` records which.
   - Descriptors name skills, never answers or a particular task's numbers.
   - `can` follows "Ava can now …", `next` follows "To improve, Ava
     should …" (what lifts work to the next band; band 4's extends it), and
     `start` follows "To make a start, Ava should …". Lower-case, no full
     stop. {their} becomes his, her, their or your.
   - Ids never change once published: saved classes and cross-task
     comparisons are keyed on them. Change wording freely; for a different
     skill, add a strand with a new id. Bump `version` when wording changes.

   Content descriptions are © VCAA, licensed CC BY-NC 3.0 AU.
   ========================================================================= */
(window.STRAND_LIBRARIES = window.STRAND_LIBRARIES || []).push({
  format: "strand-library/1",
  id: "vc2-maths-8",
  version: 1,
  title: "Year 8 Mathematics",
  subject: "Mathematics",
  level: "8",
  theme: "maths",
  bands: ["Towards the level (Level 7)", "At the level (Level 8)", "At the level (Level 8)", "Above the level (Level 9)"],
  band0: "Not demonstrated",
  attribution: "Victorian Curriculum F–10 Version 2.0 content elements are © VCAA, licensed CC BY-NC 3.0 AU. The curriculum can be accessed at https://f10.vcaa.vic.edu.au.",
  groups: ["Number", "Algebra", "Measurement", "Space", "Statistics", "Probability"],
  strands: [

  /* ------------------------------- Number ------------------------------- */
  { id: "m8-n01-irrational", group: "Number", code: "VC2M8N01",
    name: "Recognises rational and irrational numbers",
    start: "learn the perfect squares up to 15² and use them to find square roots",
    bands: [
      { level: "7", d: "Finds squares of numbers and square roots of perfect squares.",
        can: "find squares of numbers and square roots of perfect squares",
        next: "check whether the number under a square root is a perfect square before deciding whether the root is rational" },
      { level: "8", d: "Identifies whether a square root is rational or irrational.",
        can: "tell whether a square root is rational or irrational",
        next: "explain irrational numbers as decimals that neither end nor repeat, so they can’t be written as a fraction" },
      { level: "8", d: "Explains why numbers such as π and √2 are irrational, because they cannot be written as a fraction of integers.",
        can: "explain why numbers such as π and √2 are irrational",
        next: "sort numbers into natural numbers, integers, rationals and irrationals, and show how the sets sit inside each other" },
      { level: "9", d: "Classifies numbers as natural, integer, rational or irrational within the real number system.",
        can: "classify numbers within the real number system",
        next: "solve problems with exact answers that keep surds and π, simplifying where possible" }
    ] },

  { id: "m8-n02-exponent-laws", group: "Number", code: "VC2M8N02",
    name: "Applies the exponent laws to numbers",
    start: "write repeated multiplication such as 2 × 2 × 2 as a power, 2³",
    bands: [
      { level: "7", d: "Writes numbers in exponent notation, including as products of powers of primes.",
        can: "write numbers in exponent notation, including as products of prime powers",
        next: "add the exponents when multiplying powers of the same base, and subtract them when dividing" },
      { level: "8", d: "Applies the multiplication and division laws to powers with the same base.",
        can: "multiply and divide powers with the same base",
        next: "practise the power of a power law and the zero exponent, then combine laws one step at a time" },
      { level: "8", d: "Simplifies numerical expressions that need several exponent laws, including zero and negative integer exponents.",
        can: "simplify numerical expressions using several exponent laws, including zero and negative exponents",
        next: "use the same laws with variables, such as simplifying x³ × x⁴" },
      { level: "9", d: "Applies the exponent laws to algebraic terms with variable bases.",
        can: "apply the exponent laws to algebraic terms",
        next: "simplify algebraic expressions with negative exponents, writing answers with positive exponents" }
    ] },

  { id: "m8-n03-fractions-decimals", group: "Number", code: "VC2M8N03",
    name: "Converts between fractions and decimals",
    start: "write tenths and hundredths as both fractions and decimals, such as 3/10 = 0.3",
    bands: [
      { level: "7", d: "Finds equivalent fractions, decimals and percentages for common values.",
        can: "find equivalent fractions, decimals and percentages for common values",
        next: "divide the numerator by the denominator to turn a fraction into a decimal, and use place value to turn a decimal back into a fraction" },
      { level: "8", d: "Converts between fractions and terminating decimals.",
        can: "convert between fractions and terminating decimals",
        next: "keep dividing until the digits repeat, and show the repeating block with a dot or bar" },
      { level: "8", d: "Converts between fractions and recurring decimals, using dot or bar notation.",
        can: "convert between fractions and recurring decimals",
        next: "look at the prime factors of a denominator to predict whether its decimal will terminate or recur" },
      { level: "9", d: "Explains why a fraction gives a terminating or a recurring decimal from the prime factors of its denominator.",
        can: "explain why a fraction’s decimal terminates or recurs",
        next: "convert recurring decimals that start repeating later, such as 0.1666…, to fractions" }
    ] },

  { id: "m8-n04-integers", group: "Number", code: "VC2M8N04",
    name: "Uses the four operations with integers",
    start: "use a number line to add and subtract positive and negative numbers",
    bands: [
      { level: "7", d: "Adds and subtracts integers.",
        can: "add and subtract integers",
        next: "learn the sign rules for multiplying and dividing: the same signs give a positive, different signs a negative" },
      { level: "8", d: "Multiplies and divides integers, applying the sign rules.",
        can: "multiply and divide integers",
        next: "set out multi-step integer calculations one operation at a time, following the order of operations" },
      { level: "8", d: "Evaluates integer expressions with several operations, using the order of operations.",
        can: "evaluate integer expressions with several operations",
        next: "take care with powers of negative numbers, noticing the difference between (−3)² and −3²" },
      { level: "9", d: "Evaluates integer expressions with powers and brackets, including negative bases.",
        can: "evaluate integer expressions with powers and negative bases",
        next: "substitute negative values into algebraic expressions, such as finding 2x² − 3x when x = −4" }
    ] },

  { id: "m8-n04-rationals", group: "Number", code: "VC2M8N04",
    name: "Uses the four operations with fractions and decimals",
    start: "find a common denominator to add and subtract fractions",
    bands: [
      { level: "7", d: "Uses the four operations with positive fractions and decimals.",
        can: "use the four operations with positive fractions and decimals",
        next: "apply the integer sign rules to fractions and decimals, such as −3/4 × 2/5" },
      { level: "8", d: "Uses the four operations with positive and negative fractions and decimals.",
        can: "calculate with positive and negative fractions and decimals",
        next: "set out longer calculations one operation at a time, converting between fractions and decimals when it helps" },
      { level: "8", d: "Evaluates expressions that combine fractions, decimals, negative numbers and brackets, using the order of operations.",
        can: "evaluate expressions that combine fractions, decimals and negative numbers",
        next: "use rational numbers to solve worded problems, estimating first to check the answer" },
      { level: "9", d: "Solves multi-step problems with rational numbers in unfamiliar contexts, estimating to check that the answer is reasonable.",
        can: "solve multi-step problems with rational numbers, checking with an estimate",
        next: "compare different strategies for a calculation and explain which is most efficient" }
    ] },

  { id: "m8-n05-percentages", group: "Number", code: "VC2M8N05",
    name: "Solves problems with percentages",
    start: "find 10% and 1% of an amount and build other percentages from them",
    bands: [
      { level: "7", d: "Finds a percentage of a quantity.",
        can: "find a percentage of a quantity",
        next: "use a multiplier, such as 1.15 for a 15% increase, to increase or decrease an amount" },
      { level: "8", d: "Increases or decreases a quantity by a percentage.",
        can: "increase or decrease a quantity by a percentage",
        next: "divide the change by the original amount and multiply by 100 to find a percentage change" },
      { level: "8", d: "Calculates a percentage increase, decrease or error from two values.",
        can: "calculate a percentage increase, decrease or error",
        next: "work backwards from a final amount, dividing by the multiplier to find the original amount" },
      { level: "9", d: "Finds the original amount after a percentage increase or decrease.",
        can: "find the original amount after a percentage change",
        next: "apply percentage changes one after another, such as two discounts in a row, and explain why they don’t simply add" }
    ] },

  { id: "m8-n06-finance-modelling", group: "Number", code: "VC2M8N06",
    name: "Models financial problems with rational numbers and percentages",
    start: "work out the price of one item from a pack price, to compare two deals",
    bands: [
      { level: "7", d: "Compares best buys using unit prices.",
        can: "compare best buys using unit prices",
        next: "find profit by subtracting the cost price from the selling price, and say whether it is a profit or a loss" },
      { level: "8", d: "Calculates a profit or loss from the cost price and the selling price.",
        can: "calculate a profit or loss",
        next: "divide the profit or loss by the cost price and multiply by 100" },
      { level: "8", d: "Calculates a profit or loss as a percentage of the cost price.",
        can: "express a profit or loss as a percentage of the cost price",
        next: "state the assumptions behind {their} calculation and check whether they are realistic" },
      { level: "9", d: "Evaluates a financial model, explaining its assumptions and the effect of changing them.",
        can: "evaluate a financial model and its assumptions",
        next: "use a model to compare two financial options, such as two phone plans, and justify a recommendation" }
    ] },

  /* ------------------------------- Algebra ------------------------------ */
  { id: "m8-a01-expand", group: "Algebra", code: "VC2M8A01",
    name: "Expands and simplifies linear expressions",
    start: "group terms with the same variable, such as 3x + 2x = 5x",
    bands: [
      { level: "7", d: "Simplifies expressions by collecting like terms.",
        can: "simplify expressions by collecting like terms",
        next: "multiply every term inside a bracket by the term outside it" },
      { level: "8", d: "Expands a bracket using the distributive law, such as 3(2x − 5).",
        can: "expand a bracket using the distributive law",
        next: "take care with a negative outside a bracket, which changes every sign inside, then collect like terms" },
      { level: "8", d: "Expands and simplifies expressions with more than one bracket or a negative multiplier, such as 2(x + 4) − 3(x − 1).",
        can: "expand and simplify expressions with several brackets",
        next: "multiply each term in the first bracket by each term in the second" },
      { level: "9", d: "Expands binomial products, such as (x + 3)(x − 2).",
        can: "expand binomial products",
        next: "expand perfect squares and the difference of two squares, and spot the patterns" }
    ] },

  { id: "m8-a01-factorise", group: "Algebra", code: "VC2M8A01",
    name: "Factorises linear expressions",
    start: "list the factors of two numbers and find the largest one they share",
    bands: [
      { level: "7", d: "Finds the highest common factor of two numbers or terms.",
        can: "find the highest common factor of two numbers or terms",
        next: "write the highest common factor outside the bracket, then check by expanding" },
      { level: "8", d: "Factorises a linear expression by taking out a numerical common factor, such as 6x + 9 = 3(2x + 3).",
        can: "factorise a linear expression by taking out a numerical common factor",
        next: "take out a negative or a variable as part of the common factor" },
      { level: "8", d: "Factorises an expression with a negative or algebraic common factor, such as −4x − 8 or 3xy + 6x.",
        can: "factorise with a negative or algebraic common factor",
        next: "look for two numbers that multiply to the constant term and add to the coefficient of x" },
      { level: "9", d: "Factorises monic quadratic expressions, such as x² + 5x + 6.",
        can: "factorise monic quadratic expressions",
        next: "factorise a difference of two squares and non-monic quadratics" }
    ] },

  { id: "m8-a02-graph", group: "Algebra", code: "VC2M8A02",
    name: "Graphs linear relations",
    start: "plot points given as coordinates (x, y) on the Cartesian plane",
    bands: [
      { level: "7", d: "Plots points from a table of values generated by a rule.",
        can: "plot points from a table of values",
        next: "substitute each x value into the rule to complete the table, then join the points with a ruled line" },
      { level: "8", d: "Graphs a linear relation from its rule, using a table of values.",
        can: "graph a linear relation from its rule",
        next: "use the point where two graphs meet to solve an equation, and check the answer by substitution" },
      { level: "8", d: "Solves a linear equation graphically by reading where two lines meet.",
        can: "solve a linear equation from a graph",
        next: "describe how steep a line is using rise over run" },
      { level: "9", d: "Finds the gradient of a line from two points on its graph.",
        can: "find the gradient of a line from two points",
        next: "write the rule of a line from its graph, using its gradient and y-intercept" }
    ] },

  { id: "m8-a02-equations", group: "Algebra", code: "VC2M8A02",
    name: "Solves linear equations",
    start: "solve one-step equations by asking which number makes the equation true",
    bands: [
      { level: "7", d: "Solves one- and two-step linear equations with whole-number solutions.",
        can: "solve one- and two-step linear equations",
        next: "undo each operation in reverse order, doing the same to both sides, and check by substituting the answer" },
      { level: "8", d: "Solves linear equations with fraction, decimal or negative solutions.",
        can: "solve linear equations with fraction, decimal or negative solutions",
        next: "expand any brackets first, then gather the variable on one side" },
      { level: "8", d: "Solves linear equations with brackets or with the variable on both sides.",
        can: "solve linear equations with brackets or the variable on both sides",
        next: "use the same steps as solving an equation to change the subject of a formula" },
      { level: "9", d: "Rearranges a formula to make a different variable the subject.",
        can: "rearrange a formula to change its subject",
        next: "solve equations with the variable in a fraction, such as (2x + 1)/3 = x − 4" }
    ] },

  { id: "m8-a02-inequalities", group: "Algebra", code: "VC2M8A02",
    name: "Solves one-variable inequalities",
    start: "read the symbols <, >, ≤ and ≥ and say which numbers make a statement like x > 2 true",
    bands: [
      { level: "7", d: "Represents an inequality such as x ≥ 3 on a number line.",
        can: "show an inequality on a number line",
        next: "solve an inequality the same way as an equation, then show the answer on a number line" },
      { level: "8", d: "Solves one- and two-step linear inequalities.",
        can: "solve one- and two-step linear inequalities",
        next: "reverse the inequality sign when multiplying or dividing both sides by a negative number" },
      { level: "8", d: "Solves an inequality where multiplying or dividing by a negative number reverses the sign.",
        can: "solve inequalities that need the sign reversed",
        next: "write an inequality from a worded situation, such as a budget limit, and interpret the answer" },
      { level: "9", d: "Writes and solves an inequality to model a practical situation.",
        can: "write and solve an inequality for a practical situation",
        next: "solve inequalities with the variable on both sides, testing a value from {their} solution to check it" }
    ] },

  { id: "m8-a03-linear-modelling", group: "Algebra", code: "VC2M8A03",
    name: "Models applied problems with linear relations",
    start: "substitute numbers into a simple formula, such as the cost of n tickets at $12 each",
    bands: [
      { level: "7", d: "Substitutes values into an everyday formula to find an unknown.",
        can: "substitute into an everyday formula",
        next: "identify the fixed amount and the rate of change in a situation and write them as a rule" },
      { level: "8", d: "Writes a linear rule for a practical situation, such as a fixed fee plus a cost per hour.",
        can: "write a linear rule for a practical situation",
        next: "use {their} rule to answer the question, then say what the answer means in the situation" },
      { level: "8", d: "Interprets the solution of a linear model in terms of the context.",
        can: "interpret the solution of a linear model in context",
        next: "test {their} model against the situation and say where it stops being realistic" },
      { level: "9", d: "Evaluates a linear model, explaining where it fits the situation and where it breaks down.",
        can: "evaluate a linear model and its limits",
        next: "compare a linear model with another kind of model and justify which fits the data better" }
    ] },

  { id: "m8-a04-error-algorithms", group: "Algebra", code: "VC2M8A04",
    name: "Uses algorithms and testing to find and correct errors",
    start: "follow a flowchart or a list of steps from start to finish",
    bands: [
      { level: "7", d: "Follows the steps of an algorithm to produce a result.",
        can: "follow an algorithm step by step",
        next: "work through a check-digit algorithm one step at a time, recording the result of each step" },
      { level: "8", d: "Uses a check-digit algorithm to decide whether a code, such as an ISBN, is valid.",
        can: "use a check-digit algorithm to test whether a code is valid",
        next: "when a check fails, test each digit or step in turn to find the error" },
      { level: "8", d: "Uses a testing procedure to locate and correct an error in a code or a calculation.",
        can: "locate and correct an error using a testing procedure",
        next: "explain which errors {their} test can catch and which it misses" },
      { level: "9", d: "Refines an algorithm after testing so that it catches more kinds of error.",
        can: "refine an algorithm so that it catches more errors",
        next: "design {their} own error-checking algorithm and test it with deliberately wrong inputs" }
    ] },

  { id: "m8-a05-conjectures", group: "Algebra", code: "VC2M8A05",
    name: "Investigates linear relations with digital tools",
    start: "type a rule into a graphing tool and describe the line it draws",
    bands: [
      { level: "7", d: "Describes the effect of changing one value in a formula, using a spreadsheet or graphing tool.",
        can: "describe the effect of changing one value in a formula",
        next: "change one number in a linear rule at a time and record what happens to the graph" },
      { level: "8", d: "Makes a conjecture about how changing a number in a linear rule changes its graph.",
        can: "make a conjecture about how a linear rule shapes its graph",
        next: "test {their} conjecture with new examples, including ones that might break it" },
      { level: "8", d: "Tests a conjecture about linear relations with further examples in a digital tool.",
        can: "test a conjecture about linear relations",
        next: "write {their} finding as a general rule, using y = mx + c" },
      { level: "9", d: "Generalises the effect of changing the gradient and y-intercept on a family of linear graphs.",
        can: "generalise how the gradient and y-intercept change a linear graph",
        next: "extend the investigation to non-linear relations, such as y = x² + c" }
    ] },

  /* ----------------------------- Measurement ---------------------------- */
  { id: "m8-m01-area-perimeter", group: "Measurement", code: "VC2M8M01",
    name: "Finds the area and perimeter of composite shapes",
    start: "find the area of a rectangle with A = l × w and give the answer in square units",
    bands: [
      { level: "7", d: "Uses formulas to find the area of rectangles, triangles and parallelograms.",
        can: "find the area of rectangles, triangles and parallelograms",
        next: "work out any missing side lengths from the ones given before adding round the shape" },
      { level: "8", d: "Finds the perimeter of irregular and composite shapes, working out missing side lengths.",
        can: "find the perimeter of composite shapes",
        next: "split a composite shape into rectangles and triangles, or subtract the missing piece, labelling each part" },
      { level: "8", d: "Finds the area of composite shapes by adding or subtracting simpler shapes.",
        can: "find the area of composite shapes",
        next: "draw the net of a prism and add the areas of its faces" },
      { level: "9", d: "Finds the surface area of a right prism.",
        can: "find the surface area of a right prism",
        next: "find the surface area of cylinders and composite solids" }
    ] },

  { id: "m8-m02-volume", group: "Measurement", code: "VC2M8M02",
    name: "Finds the volume and capacity of right prisms",
    start: "count unit cubes to find the volume of a rectangular prism, then use V = l × w × h",
    bands: [
      { level: "7", d: "Finds the volume of rectangular and triangular prisms.",
        can: "find the volume of rectangular and triangular prisms",
        next: "find the area of the cross-section first, then multiply by the length of the prism" },
      { level: "8", d: "Finds the volume of any right prism using V = Ah.",
        can: "find the volume of a right prism using V = Ah",
        next: "use 1 cm³ = 1 mL and 1 m³ = 1000 L to give answers in the units asked for" },
      { level: "8", d: "Converts between units of volume and capacity to solve problems.",
        can: "convert between units of volume and capacity",
        next: "treat a cylinder as a prism with a circular cross-section" },
      { level: "9", d: "Finds the volume of cylinders and composite solids.",
        can: "find the volume of cylinders and composite solids",
        next: "solve problems that combine volume with rates, such as how long a tank takes to fill" }
    ] },

  { id: "m8-m03-circles", group: "Measurement", code: "VC2M8M03",
    name: "Finds the circumference and area of circles",
    start: "measure the radius and diameter of a circle and see that the diameter is twice the radius",
    bands: [
      { level: "7", d: "Describes the relationship between the radius, diameter and circumference of a circle.",
        can: "describe how the radius, diameter and circumference are related",
        next: "use C = πd, or C = 2πr when given the radius" },
      { level: "8", d: "Calculates the circumference of a circle from its radius or diameter.",
        can: "calculate the circumference of a circle",
        next: "use A = πr², halving the diameter first if that is what is given" },
      { level: "8", d: "Calculates the area of a circle from its radius or diameter.",
        can: "calculate the area of a circle",
        next: "work out what fraction of a circle a sector is, then use it to find the sector’s area and arc length" },
      { level: "9", d: "Finds the perimeter and area of composite shapes that include sectors or semicircles.",
        can: "find the perimeter and area of shapes that include sectors",
        next: "work backwards from a circumference or an area to find the radius" }
    ] },

  { id: "m8-m04-time", group: "Measurement", code: "VC2M8M04",
    name: "Solves problems with time, duration and time zones",
    start: "read times on a 24-hour clock, such as 1730 as 5:30 pm",
    bands: [
      { level: "7", d: "Converts between 12-hour and 24-hour time.",
        can: "convert between 12-hour and 24-hour time",
        next: "count on to the next hour, then in whole hours, then the remaining minutes, to find a duration" },
      { level: "8", d: "Calculates the duration between two times, including across midnight.",
        can: "calculate a duration, including across midnight",
        next: "add or subtract the time difference to change time zones, checking whether the date changes" },
      { level: "8", d: "Converts a time from one time zone to another using the time difference.",
        can: "convert a time between time zones",
        next: "change departure and arrival times into one time zone before finding how long a flight takes" },
      { level: "9", d: "Solves travel problems across several time zones, including flights that cross the date line.",
        can: "solve travel problems across several time zones",
        next: "plan a multi-leg journey across time zones and present the times clearly" }
    ] },

  { id: "m8-m05-rates", group: "Measurement", code: "VC2M8M05",
    name: "Uses rates to compare quantities",
    start: "work out how much one item costs from the cost of several",
    bands: [
      { level: "7", d: "Writes a ratio of two quantities in simplest form.",
        can: "write a ratio in simplest form",
        next: "divide to find the amount per one unit, and write the units with a slash, such as km/h" },
      { level: "8", d: "Writes a rate in simplest form with its units, such as 60 km/h.",
        can: "write a rate in simplest form with its units",
        next: "convert rates to the same units, such as km/h to m/s, before comparing them" },
      { level: "8", d: "Compares two rates by converting them to the same units.",
        can: "compare two rates in the same units",
        next: "use a rate to find an unknown quantity, such as the cost of 7 kg at $3.20/kg" },
      { level: "9", d: "Solves problems involving direct proportion.",
        can: "solve problems involving direct proportion",
        next: "find the constant of proportionality from a table or graph and use it to make predictions" }
    ] },

  { id: "m8-m06-pythagoras", group: "Measurement", code: "VC2M8M06",
    name: "Uses Pythagoras’ theorem",
    start: "find the longest side of a right-angled triangle, opposite the right angle",
    bands: [
      { level: "7", d: "Finds squares and square roots of numbers, using a calculator where needed.",
        can: "find squares and square roots",
        next: "label the hypotenuse as the side opposite the right angle, then use c² = a² + b²" },
      { level: "8", d: "Finds the length of the hypotenuse using Pythagoras’ theorem.",
        can: "find the hypotenuse using Pythagoras’ theorem",
        next: "rearrange to a² = c² − b² when the hypotenuse is given" },
      { level: "8", d: "Finds the length of a shorter side using Pythagoras’ theorem.",
        can: "find a shorter side using Pythagoras’ theorem",
        next: "draw a diagram for a worded problem and find the right-angled triangle in it" },
      { level: "9", d: "Solves problems that use Pythagoras’ theorem more than once, such as in three-dimensional objects.",
        can: "solve problems that use Pythagoras’ theorem more than once",
        next: "use the converse of Pythagoras’ theorem to test whether a triangle is right-angled" }
    ] },

  { id: "m8-m07-ratio-rate-modelling", group: "Measurement", code: "VC2M8M07",
    name: "Models practical problems with ratios and rates",
    start: "write a ratio such as 2 : 3 from a picture or a recipe",
    bands: [
      { level: "7", d: "Uses a ratio to solve a practical problem, such as scaling a recipe.",
        can: "use a ratio to solve a practical problem",
        next: "add the parts of the ratio, find the size of one part, then multiply" },
      { level: "8", d: "Divides a quantity in a given ratio.",
        can: "divide a quantity in a given ratio",
        next: "use speed = distance ÷ time, rearranged for the quantity asked for" },
      { level: "8", d: "Solves distance–time problems for travel at a constant speed.",
        can: "solve distance–time problems at a constant speed",
        next: "state what {their} model assumes, such as a constant speed, and judge whether it is realistic" },
      { level: "9", d: "Evaluates a ratio or rate model, explaining its assumptions and the effect of changing them.",
        can: "evaluate a ratio or rate model and its assumptions",
        next: "build a model that combines several rates, such as a trip with stops and changes of speed" }
    ] },

  /* -------------------------------- Space ------------------------------- */
  { id: "m8-sp01-congruence", group: "Space", code: "VC2M8SP01",
    name: "Identifies congruent and similar shapes",
    start: "decide whether two shapes are the same shape and size by tracing and turning one",
    bands: [
      { level: "7", d: "Describes a translation, reflection or rotation of a shape on the Cartesian plane.",
        can: "describe a translation, reflection or rotation",
        next: "match corresponding sides and angles, then name the congruence test that applies" },
      { level: "8", d: "Identifies congruent triangles using the SSS, SAS, ASA and RHS conditions.",
        can: "identify congruent triangles using the congruence tests",
        next: "find the scale factor from a pair of matching sides and use it to find a missing side" },
      { level: "8", d: "Finds a missing side of similar triangles using the scale factor.",
        can: "find a missing side of similar triangles using the scale factor",
        next: "explain why reflections keep a shape congruent while enlargements make it similar" },
      { level: "9", d: "Explains which features of a shape stay the same and which change under an enlargement.",
        can: "explain what an enlargement keeps and what it changes",
        next: "use similar triangles to solve practical problems, such as finding a tree’s height from its shadow" }
    ] },

  { id: "m8-sp02-quadrilaterals", group: "Space", code: "VC2M8SP02",
    name: "Establishes and uses the properties of quadrilaterals",
    start: "name the special quadrilaterals and describe their sides and angles",
    bands: [
      { level: "7", d: "Classifies quadrilaterals by their side and angle properties.",
        can: "classify quadrilaterals by their sides and angles",
        next: "use parallel-line angle rules and the 360° angle sum to find unknown angles in quadrilaterals" },
      { level: "8", d: "Uses the properties of quadrilaterals to find unknown angles and sides.",
        can: "use quadrilateral properties to find unknown angles and sides",
        next: "draw a diagonal to split a quadrilateral into two triangles and look for a congruent pair" },
      { level: "8", d: "Explains a property of a quadrilateral using congruent triangles, such as why the opposite angles of a parallelogram are equal.",
        can: "explain a quadrilateral property using congruent triangles",
        next: "set out a geometric argument as numbered steps, each with a reason" },
      { level: "9", d: "Writes a geometric proof of a quadrilateral property, giving a reason for each step.",
        can: "prove a quadrilateral property with reasons",
        next: "prove properties of other shapes, such as the diagonals of a rhombus meeting at right angles" }
    ] },

  { id: "m8-sp03-3d-position", group: "Space", code: "VC2M8SP03",
    name: "Describes position in three dimensions",
    start: "plot points (x, y) on a two-dimensional grid",
    bands: [
      { level: "7", d: "Represents a three-dimensional object in two dimensions, such as with a net or an isometric drawing.",
        can: "represent a three-dimensional object in two dimensions",
        next: "read three-dimensional coordinates in order: along, across, then up" },
      { level: "8", d: "Locates and plots points using three-dimensional coordinates (x, y, z).",
        can: "locate and plot points with three-dimensional coordinates",
        next: "describe the same position with coordinates and in words, and say which is clearer" },
      { level: "8", d: "Describes the position of an object in three dimensions in more than one way.",
        can: "describe a position in three dimensions in more than one way",
        next: "use Pythagoras’ theorem to find the distance between two points in three dimensions" },
      { level: "9", d: "Finds the distance between two points in three dimensions.",
        can: "find the distance between two points in three dimensions",
        next: "model a real space, such as a classroom, with three-dimensional coordinates" }
    ] },

  { id: "m8-sp04-shape-algorithms", group: "Space", code: "VC2M8SP04",
    name: "Designs algorithms to test congruence and similarity",
    start: "sort a set of shapes using yes/no questions about their sides and angles",
    bands: [
      { level: "7", d: "Follows an algorithm that sorts shapes by their attributes.",
        can: "follow an algorithm that sorts shapes",
        next: "write {their} steps as yes/no decisions, such as ‘Are all three pairs of sides equal?’" },
      { level: "8", d: "Designs an algorithm that decides whether two triangles are congruent.",
        can: "design an algorithm that tests triangles for congruence",
        next: "test {their} algorithm with pairs of shapes that should pass and pairs that should not" },
      { level: "8", d: "Tests a congruence or similarity algorithm with examples, including cases designed to break it.",
        can: "test a congruence or similarity algorithm",
        next: "fix any case {their} algorithm gets wrong and describe how the change works" },
      { level: "9", d: "Refines a geometric algorithm after testing, explaining how the change improves it.",
        can: "refine a geometric algorithm after testing",
        next: "extend {their} algorithm to test the similarity of other shapes" }
    ] },

  /* ------------------------------ Statistics ---------------------------- */
  { id: "m8-st01-sampling", group: "Statistics", code: "VC2M8ST01",
    name: "Explains populations, samples and ways of collecting data",
    start: "say where a set of data came from and who collected it",
    bands: [
      { level: "7", d: "Identifies whether data comes from a primary or a secondary source.",
        can: "identify primary and secondary sources of data",
        next: "decide whether data was collected from everyone in a group or from part of it" },
      { level: "8", d: "Distinguishes between a population and a sample.",
        can: "distinguish between a population and a sample",
        next: "weigh up the cost, time and accuracy of a census, a sample, an experiment and an observation" },
      { level: "8", d: "Explains the practicalities of collecting data by a census, a sample, an experiment or an observation.",
        can: "explain the practicalities of different ways of collecting data",
        next: "identify who is left out of a sample and how that could change the results" },
      { level: "9", d: "Explains how the choice of sampling method can bias the results of a survey.",
        can: "explain how a sampling method can bias results",
        next: "critique the sampling behind a survey reported in the media" }
    ] },

  { id: "m8-st02-distributions", group: "Statistics", code: "VC2M8ST02",
    name: "Analyses and reports on the distribution of data",
    start: "put the data in order and find the middle value and the range",
    bands: [
      { level: "7", d: "Calculates the mean, median, mode and range of a data set.",
        can: "calculate the mean, median, mode and range",
        next: "use a dot plot or stem-and-leaf plot to describe where the data clusters and how spread out it is" },
      { level: "8", d: "Describes the shape, centre and spread of a distribution from a data display.",
        can: "describe the shape, centre and spread of a distribution",
        next: "back up each statement about the data with a statistic, written in the context of the question" },
      { level: "8", d: "Reports on a distribution in context, using summary statistics to support a conclusion.",
        can: "report on a distribution in context, backed by statistics",
        next: "compare the mean and median when there are outliers, and explain which is more useful" },
      { level: "9", d: "Describes the effect of an outlier on the mean, median and range.",
        can: "describe the effect of an outlier on summary statistics",
        next: "compare two distributions using back-to-back displays" }
    ] },

  { id: "m8-st03-sample-variation", group: "Statistics", code: "VC2M8ST03",
    name: "Compares random samples and the effect of sample size",
    start: "take a random sample from a population, such as names drawn from a hat",
    bands: [
      { level: "7", d: "Compares the results of a small and a large number of trials of a chance experiment.",
        can: "compare results from a small and a large number of trials",
        next: "take several random samples of the same size and record the mean or proportion of each" },
      { level: "8", d: "Compares the distributions of random samples of the same size from one population.",
        can: "compare random samples of the same size",
        next: "repeat with larger samples and compare how far apart the results are" },
      { level: "8", d: "Explains how a larger sample size reduces the variation between samples.",
        can: "explain how sample size affects the variation between samples",
        next: "use sample results to estimate a value for the whole population" },
      { level: "9", d: "Estimates a population mean or proportion from a sample, acknowledging the uncertainty.",
        can: "estimate a population value from a sample",
        next: "describe how much an estimate could change with a different sample" }
    ] },

  { id: "m8-st04-investigation", group: "Statistics", code: "VC2M8ST04",
    name: "Plans and conducts a statistical investigation",
    start: "write a question that data could answer, such as ‘How long do Year 8 students sleep?’",
    bands: [
      { level: "7", d: "Poses a statistical question that can be answered with data.",
        can: "pose a statistical question",
        next: "plan who will be in the sample and how it will be chosen fairly" },
      { level: "8", d: "Collects data ethically from a fair sample of a population.",
        can: "collect data ethically from a fair sample",
        next: "use the sample results to say what is likely to be true of the whole population, using words like ‘probably’" },
      { level: "8", d: "Makes an inference about a population from sample data, acknowledging uncertainty.",
        can: "make an inference about a population, acknowledging uncertainty",
        next: "say how strong the evidence is for {their} conclusion and what would make it stronger" },
      { level: "9", d: "Evaluates the strength of the evidence for a conclusion, discussing the limitations of the investigation.",
        can: "evaluate the evidence for a conclusion",
        next: "compare {their} findings with published data and explain any differences" }
    ] },

  /* ------------------------------ Probability --------------------------- */
  { id: "m8-p01-complementary", group: "Probability", code: "VC2M8P01",
    name: "Uses complementary events to find probabilities",
    start: "list the possible outcomes of rolling a die or spinning a spinner",
    bands: [
      { level: "7", d: "Assigns probabilities to the outcomes of a single-stage experiment.",
        can: "assign probabilities to outcomes",
        next: "describe what ‘not’ the event means, so that an event and its complement cover every outcome" },
      { level: "8", d: "Identifies the complement of an event.",
        can: "identify the complement of an event",
        next: "use P(not A) = 1 − P(A)" },
      { level: "8", d: "Calculates the probability of an event from the probability of its complement.",
        can: "find a probability from its complement",
        next: "use the complement when it is quicker, as in ‘at least one’ problems" },
      { level: "9", d: "Uses complementary events to solve multi-step problems, such as the chance of at least one success.",
        can: "use complements to solve multi-step problems",
        next: "combine complements with tree diagrams for two-step experiments" }
    ] },

  { id: "m8-p02-two-events", group: "Probability", code: "VC2M8P02",
    name: "Finds probabilities for two events with tables and diagrams",
    start: "list all the outcomes of a single coin toss or die roll",
    bands: [
      { level: "7", d: "Identifies the sample space of a single-stage experiment.",
        can: "identify the sample space of a single-stage experiment",
        next: "organise the outcomes of two events in a table or tree so none are missed" },
      { level: "8", d: "Lists all outcomes of two events using a two-way table, tree diagram or Venn diagram.",
        can: "list all outcomes of two events with a table or diagram",
        next: "count the favourable outcomes and divide by the total number of outcomes" },
      { level: "8", d: "Uses a two-way table, tree diagram or Venn diagram to find the probability of an event.",
        can: "find a probability from a table or diagram",
        next: "check whether the first event changes the second, as when drawing without replacement" },
      { level: "9", d: "Finds probabilities for two-step experiments without replacement.",
        can: "find probabilities without replacement",
        next: "use a Venn diagram to find probabilities with ‘and’, ‘or’ and ‘not’" }
    ] },

  { id: "m8-p03-simulations", group: "Probability", code: "VC2M8P03",
    name: "Conducts chance experiments and simulations",
    start: "toss a coin or roll a die many times and tally the results",
    bands: [
      { level: "7", d: "Compares the observed results of a repeated chance experiment with the predicted results.",
        can: "compare observed and predicted results",
        next: "use a spreadsheet or random number generator to repeat an experiment many times" },
      { level: "8", d: "Runs a simulation of a compound event using a digital tool.",
        can: "run a simulation of a compound event",
        next: "divide the number of times the event happened by the number of trials" },
      { level: "8", d: "Estimates the probability of a compound event from the relative frequency in a simulation.",
        can: "estimate a probability from a simulation",
        next: "plan {their} own simulation, deciding what each random number stands for" },
      { level: "9", d: "Designs a simulation to estimate a probability that cannot be calculated exactly.",
        can: "design a simulation to estimate a probability",
        next: "compare a simulation estimate with a calculated probability and explain any difference" }
    ] }
  ]
});
