/* Year 7 Mathematics — CAT 6 Geometry & Measurement rubric (2026).

   Built from George's "2026 Geometry & Measurement Rubric Generator" workbook
   (CATS 2026/CAT 6): the same 22 marking columns and maximums (Section A 46,
   Section B 13), and each of its 13 skills is a band descriptor here.
   Towards (Levels 5–6) is band 1, the Level 7 skills bands 2–3, the Level 8
   skills band 4. A band counts at half its marks, as in the workbook. The
   overall level is the engine's own (weighted by marks), not the workbook's
   Expected Level formula. Codes are the Level 7 content descriptions.

   Plain JSON between the braces (opens in tools/rubric-marker.html too).
   storageKey and save rules: see year7-science/space/rubric-data.js. */
window.RUBRIC = {
  "format": "rubric-marker/1",
  "id": "y7-maths-cat6",
  "version": 1,
  "title": "Geometry & Measurement CAT",
  "task": "Geometry & Measurement (CAT 6)",
  "context": "Year 7 Mathematics · Geometry & Measurement",
  "eyebrow": "Year 7 Mathematics · Common Assessment Task",
  "subtitle": "CAT 6 rubric & report generator",
  "back": {
    "href": "../index.html",
    "label": "Year 7 Mathematics"
  },
  "theme": "maths",
  "noun": {
    "task": "test",
    "item": "question"
  },
  "fileStem": "cat6-geometry-measurement",
  "storageKey": "y7-maths-cat6-rubric:v1",
  "columnOrder": "question",
  "total": 59,
  "pass": 0.5,
  "band0": "Not demonstrated",
  "bands": [
    "Towards the level (Levels 5–6)",
    "At the level (Level 7)",
    "At the level (Level 7)",
    "Above the level (Level 8)"
  ],
  "parts": [
    {
      "id": "A",
      "name": "Section A · 46 marks"
    },
    {
      "id": "B",
      "name": "Section B · 13 marks"
    }
  ],
  "strands": [
    {
      "id": "len",
      "code": "VC2M7M03",
      "name": "Measures length and perimeter, and works with circles",
      "sub": "Q1–Q3, Q11, Q12, B2, B3",
      "start": "convert between mm, cm, m and km by multiplying or dividing by 10, 100 or 1000",
      "bands": [
        {
          "q": "Q1, Q2, Q3",
          "d": "Converts between metric units of length (mm, cm, m, km) and finds the perimeter of shapes, including with tick marks and compound shapes."
        },
        {
          "q": "Q11",
          "d": "States the radius of a circle from its diameter and calculates the circumference."
        },
        {
          "q": "Q12",
          "d": "Describes the relationship between π, radius and diameter, calculating circumference in more than one way and as an exact value."
        },
        {
          "q": "B2, B3",
          "d": "Finds the area of a circle and the perimeter and area of a sector."
        }
      ],
      "can": [
        "convert between metric units of length and find the perimeter of a shape",
        "find the radius of a circle and calculate its circumference",
        "use C = πd and C = 2πr, give an exact answer in terms of π and convert it to other units",
        "find the area of a circle and the perimeter and area of a sector"
      ],
      "next": [
        "halve the diameter to get the radius, then use C = πd to find a circumference",
        "practise writing circumference both ways (πd and 2πr) and leaving the answer in terms of π",
        "find the area of a circle with A = πr², then work out what fraction of the circle a sector is",
        "combine arc lengths and areas of sectors in composite shapes"
      ],
      "weight": 24
    },
    {
      "id": "area",
      "code": "VC2M7M01",
      "name": "Converts units of area and finds the area of shapes",
      "sub": "Q8, Q9",
      "start": "find the area of a rectangle with A = l × w and write the answer in square units",
      "bands": [
        {
          "q": "",
          "d": ""
        },
        {
          "q": "Q8",
          "d": "Converts between metric units of area (mm², cm², m²)."
        },
        {
          "q": "Q9a, Q9b",
          "d": "Finds the area of rectangles, triangles and parallelograms using formulas."
        },
        {
          "q": "Q9c, Q9d",
          "d": "Finds the area of composite shapes and shaded regions."
        }
      ],
      "can": [
        "",
        "convert between units of area",
        "use formulas to find the area of rectangles, triangles and parallelograms",
        "find the area of composite shapes by adding and subtracting simpler shapes"
      ],
      "next": [
        "",
        "use A = ½ × b × h for triangles and A = b × h for parallelograms, using the perpendicular height",
        "split a composite shape into rectangles and triangles, or subtract the cut-out piece",
        "set out composite-area working so each part is labelled before it is added or subtracted"
      ],
      "weight": 12
    },
    {
      "id": "vol",
      "code": "VC2M7M02",
      "name": "Finds the volume of prisms",
      "sub": "Q10, B1",
      "start": "count the cubes in each layer of a rectangular prism, then multiply by the number of layers",
      "bands": [
        {
          "q": "",
          "d": ""
        },
        {
          "q": "Q10",
          "d": "Finds the volume of rectangular prisms and cubes, stating the formula."
        },
        {
          "q": "B1a",
          "d": "Finds the volume of a triangular prism using V = A × l."
        },
        {
          "q": "B1b, B1c",
          "d": "Finds the volume of prisms with composite cross-sections by first finding the area of the cross-section."
        }
      ],
      "can": [
        "",
        "find the volume of a rectangular prism or cube with V = l × w × h",
        "find the volume of a triangular prism with V = A × l",
        "find the volume of prisms with composite cross-sections"
      ],
      "next": [
        "",
        "see every prism as cross-section area × length, starting with a triangular prism",
        "find the area of a composite cross-section first, then multiply by the length",
        "check volume answers with cubic units and an estimate"
      ],
      "weight": 11
    },
    {
      "id": "ang",
      "code": "VC2M7M04",
      "name": "Classifies angles and finds unknown angles",
      "sub": "Q4–Q7",
      "maxBand": 3,
      "start": "name an angle as acute, right, obtuse or reflex by comparing it with a right angle",
      "bands": [
        {
          "q": "Q4, Q6a, Q7a",
          "d": "Identifies acute, right, obtuse and reflex angles and finds unknown angles on a straight line and at a point."
        },
        {
          "q": "Q5, Q6b",
          "d": "Identifies and uses corresponding, alternate and co-interior angles on parallel lines."
        },
        {
          "q": "Q6c, Q7b",
          "d": "Uses the angle sum of a triangle and a quadrilateral to find unknown angles."
        }
      ],
      "can": [
        "name angle types and find unknown angles on a line and at a point",
        "use corresponding, alternate and co-interior angles on parallel lines",
        "use the angle sum of a triangle and a quadrilateral to find unknown angles"
      ],
      "next": [
        "look for the F, Z and C shapes on parallel lines to name corresponding, alternate and co-interior angles",
        "use 180° for a triangle and 360° for a quadrilateral to find a missing angle",
        "give a reason for every step when several angle facts are used together"
      ],
      "weight": 12
    }
  ],
  "criteria": [
    {
      "id": "Q1",
      "q": "Q1",
      "part": "A",
      "label": "Converts units of length (cm → km, mm → cm)",
      "strand": "len",
      "band": 1,
      "max": 2
    },
    {
      "id": "Q2",
      "q": "Q2",
      "part": "A",
      "label": "Compares two lengths in different units",
      "strand": "len",
      "band": 1,
      "max": 2
    },
    {
      "id": "Q3",
      "q": "Q3",
      "part": "A",
      "label": "Perimeter of three shapes, incl. tick marks and a compound shape",
      "strand": "len",
      "band": 1,
      "max": 6
    },
    {
      "id": "Q4",
      "q": "Q4",
      "part": "A",
      "label": "Names angle types (acute, right, obtuse, reflex)",
      "strand": "ang",
      "band": 1,
      "max": 2
    },
    {
      "id": "Q5",
      "q": "Q5",
      "part": "A",
      "label": "Names alternate and corresponding angles",
      "strand": "ang",
      "band": 2,
      "max": 2
    },
    {
      "id": "Q6a",
      "q": "Q6",
      "part": "A",
      "label": "Unknown angle on a line / at a point",
      "strand": "ang",
      "band": 1,
      "max": 2,
      "sub": "a"
    },
    {
      "id": "Q6b",
      "q": "Q6",
      "part": "A",
      "label": "Unknown angle on parallel lines",
      "strand": "ang",
      "band": 2,
      "max": 2,
      "sub": "b"
    },
    {
      "id": "Q6c",
      "q": "Q6",
      "part": "A",
      "label": "Unknown angle using an angle sum",
      "strand": "ang",
      "band": 3,
      "max": 2,
      "sub": "c"
    },
    {
      "id": "Q7a",
      "q": "Q7",
      "part": "A",
      "label": "Supplementary angle (y)",
      "strand": "ang",
      "band": 1,
      "max": 1,
      "sub": "a"
    },
    {
      "id": "Q7b",
      "q": "Q7",
      "part": "A",
      "label": "Angle sum of the triangle (x)",
      "strand": "ang",
      "band": 3,
      "max": 1,
      "sub": "b"
    },
    {
      "id": "Q8",
      "q": "Q8",
      "part": "A",
      "label": "Converts units of area (cm² → mm², m² → cm²)",
      "strand": "area",
      "band": 2,
      "max": 2
    },
    {
      "id": "Q9a",
      "q": "Q9",
      "part": "A",
      "label": "Area of a rectangle / triangle / parallelogram",
      "strand": "area",
      "band": 3,
      "max": 2,
      "sub": "a"
    },
    {
      "id": "Q9b",
      "q": "Q9",
      "part": "A",
      "label": "Area of a rectangle / triangle / parallelogram",
      "strand": "area",
      "band": 3,
      "max": 2,
      "sub": "b"
    },
    {
      "id": "Q9c",
      "q": "Q9",
      "part": "A",
      "label": "Area of a composite shape",
      "strand": "area",
      "band": 4,
      "max": 3,
      "sub": "c"
    },
    {
      "id": "Q9d",
      "q": "Q9",
      "part": "A",
      "label": "Area of a shaded (cut-out) region",
      "strand": "area",
      "band": 4,
      "max": 3,
      "sub": "d"
    },
    {
      "id": "Q10",
      "q": "Q10",
      "part": "A",
      "label": "Volume of a rectangular prism and a cube, with the formula",
      "strand": "vol",
      "band": 2,
      "max": 4
    },
    {
      "id": "Q11",
      "q": "Q11",
      "part": "A",
      "label": "Radius and circumference to 2 d.p.",
      "strand": "len",
      "band": 2,
      "max": 2
    },
    {
      "id": "Q12",
      "q": "Q12",
      "part": "A",
      "label": "Pizza: circumference two ways, exact value, in mm",
      "strand": "len",
      "band": 3,
      "max": 6
    },
    {
      "id": "B1a",
      "q": "B1",
      "part": "B",
      "label": "Volume of a triangular prism",
      "strand": "vol",
      "band": 3,
      "max": 1,
      "sub": "a"
    },
    {
      "id": "B1bc",
      "q": "B1",
      "part": "B",
      "label": "Volume of prisms with composite cross-sections",
      "strand": "vol",
      "band": 4,
      "max": 6,
      "sub": "b, c"
    },
    {
      "id": "B2",
      "q": "B2",
      "part": "B",
      "label": "Area of a circle to 2 d.p.",
      "strand": "len",
      "band": 4,
      "max": 2
    },
    {
      "id": "B3",
      "q": "B3",
      "part": "B",
      "label": "Perimeter and area of a sector",
      "strand": "len",
      "band": 4,
      "max": 4
    }
  ]
};
