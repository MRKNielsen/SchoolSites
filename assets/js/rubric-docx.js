/* =========================================================================
   rubric-docx.js — a Word question paper laid out from a rubric
   (tools/rubric-builder.html: Check & export → "Download question paper").

   Writes a .docx in the browser with no library: the WordprocessingML parts
   by hand and a store-only (uncompressed) ZIP around them, which Word,
   LibreOffice and Google Docs all open. Everything is plain text in the
   output; nothing from the rubric is ever treated as markup.

   The paper follows the rubric: a heading per section, a heading per
   question with its marks, and for each part
     (a)  [Write the question here]                      1 mark
          Assesses: <band descriptor> Band 2 · At the level — <strand>
          Example: <a simple example at that band>   ← italic, faint yellow
   Examples come from the strand's library entry (`eg`, per band); a strand
   written by hand gets a highlighted prompt to write one instead.

   window.RubricDocx.build(rubric, {libraries}) → Uint8Array (the .docx)
   window.RubricDocx.zip([{name, data}])         → Uint8Array (store ZIP)
   Tests: node tools/test-rubric-builder.js ("Word question paper").
   ========================================================================= */
"use strict";
(function(){

/* ---------------------------- bytes and ZIP ---------------------------- */
function utf8(s){
  s = String(s);
  if(typeof TextEncoder !== "undefined") return new TextEncoder().encode(s);
  const out = [];
  for(let i = 0; i < s.length; i++){
    let c = s.charCodeAt(i);
    if(c >= 0xd800 && c < 0xdc00 && i + 1 < s.length){ c = 0x10000 + ((c - 0xd800) << 10) + (s.charCodeAt(++i) - 0xdc00); }
    if(c < 0x80) out.push(c);
    else if(c < 0x800) out.push(0xc0 | c >> 6, 0x80 | c & 63);
    else if(c < 0x10000) out.push(0xe0 | c >> 12, 0x80 | c >> 6 & 63, 0x80 | c & 63);
    else out.push(0xf0 | c >> 18, 0x80 | c >> 12 & 63, 0x80 | c >> 6 & 63, 0x80 | c & 63);
  }
  return new Uint8Array(out);
}
const CRC = (() => { const t = new Uint32Array(256);
  for(let n = 0; n < 256; n++){ let c = n; for(let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; }
  return t; })();
function crc32(b){ let c = 0xffffffff; for(let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; }
/* files: [{name, data: string|Uint8Array}] — no folder entries (Word has
   refused files with them when opened through a co-editing service) */
function zip(files){
  const chunks = [], central = []; let off = 0;
  const DOS_TIME = 0, DOS_DATE = (2026 - 1980) << 9 | 1 << 5 | 1;
  const u16 = (v, a, i) => { a[i] = v & 255; a[i + 1] = v >>> 8 & 255; };
  const u32 = (v, a, i) => { u16(v & 0xffff, a, i); u16(v >>> 16, a, i + 2); };
  files.forEach(f => {
    const name = utf8(f.name), data = typeof f.data === "string" ? utf8(f.data) : f.data, crc = crc32(data);
    const h = new Uint8Array(30 + name.length);
    u32(0x04034b50, h, 0); u16(20, h, 4); u16(0x0800, h, 6); u16(0, h, 8); u16(DOS_TIME, h, 10); u16(DOS_DATE, h, 12);
    u32(crc, h, 14); u32(data.length, h, 18); u32(data.length, h, 22); u16(name.length, h, 26); u16(0, h, 28); h.set(name, 30);
    const c = new Uint8Array(46 + name.length);
    u32(0x02014b50, c, 0); u16(20, c, 4); u16(20, c, 6); u16(0x0800, c, 8); u16(0, c, 10); u16(DOS_TIME, c, 12); u16(DOS_DATE, c, 14);
    u32(crc, c, 16); u32(data.length, c, 20); u32(data.length, c, 24); u16(name.length, c, 28); u32(off, c, 42); c.set(name, 46);
    chunks.push(h, data); central.push(c); off += h.length + data.length;
  });
  const cdSize = central.reduce((t, c) => t + c.length, 0), end = new Uint8Array(22);
  u32(0x06054b50, end, 0); u16(files.length, end, 8); u16(files.length, end, 10); u32(cdSize, end, 12); u32(off, end, 16);
  const all = chunks.concat(central, [end]), out = new Uint8Array(all.reduce((t, c) => t + c.length, 0));
  let p = 0; all.forEach(c => { out.set(c, p); p += c.length; });
  return out;
}

/* ---------------------------- WordprocessingML ---------------------------- */
const W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main";
const R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships";
const xe = t => String(t == null ? "" : t).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]))
  .replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, "");
const PAGE_W = 11906, PAGE_H = 16838, MARGIN = 1134, TEXT_W = PAGE_W - 2 * MARGIN;   /* A4, 2 cm margins */
const INDENT = 794;                                                                     /* 1.4 cm: room for "(b)(iii)" */
const EXAMPLE_FILL = "FFF4C2";                                                          /* faint yellow */

/* a run: o = {b, i, color, sz, fill, tab} — element order follows the schema */
function run(text, o = {}){
  let pr = "";
  if(o.b) pr += "<w:b/><w:bCs/>";
  if(o.i) pr += "<w:i/><w:iCs/>";
  if(o.color) pr += `<w:color w:val="${o.color}"/>`;
  if(o.sz) pr += `<w:sz w:val="${o.sz}"/><w:szCs w:val="${o.sz}"/>`;
  if(o.fill) pr += `<w:shd w:val="clear" w:color="auto" w:fill="${o.fill}"/>`;
  return `<w:r>${pr ? "<w:rPr>" + pr + "</w:rPr>" : ""}${o.tab ? "<w:tab/>" : ""}${text !== "" && text != null ? `<w:t xml:space="preserve">${xe(text)}</w:t>` : ""}</w:r>`;
}
/* a paragraph: o = {style, keepNext, fill, tabs:[{pos, val, leader}], before, after, left, hanging, jc} */
function para(runs, o = {}){
  let pr = "";
  if(o.style) pr += `<w:pStyle w:val="${o.style}"/>`;
  if(o.keepNext) pr += "<w:keepNext/>";
  if(o.keepLines) pr += "<w:keepLines/>";
  if(o.fill) pr += `<w:shd w:val="clear" w:color="auto" w:fill="${o.fill}"/>`;
  if(o.tabs) pr += "<w:tabs>" + o.tabs.map(t => `<w:tab w:val="${t.val || "left"}"${t.leader ? ` w:leader="${t.leader}"` : ""} w:pos="${t.pos}"/>`).join("") + "</w:tabs>";
  if(o.before != null || o.after != null) pr += `<w:spacing${o.before != null ? ` w:before="${o.before}"` : ""}${o.after != null ? ` w:after="${o.after}"` : ""}/>`;
  if(o.left || o.hanging) pr += `<w:ind w:left="${o.left || 0}"${o.hanging ? ` w:hanging="${o.hanging}"` : ""}/>`;
  if(o.jc) pr += `<w:jc w:val="${o.jc}"/>`;
  return `<w:p>${pr ? "<w:pPr>" + pr + "</w:pPr>" : ""}${(runs || []).join("")}</w:p>`;
}

const STYLES = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="${W}">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="Calibri" w:cs="Calibri"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="en-AU"/></w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="80" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
  <w:pPr><w:keepNext/><w:spacing w:before="0" w:after="60"/></w:pPr><w:rPr><w:b/><w:bCs/><w:color w:val="1F3A4D"/><w:sz w:val="40"/><w:szCs w:val="40"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
  <w:pPr><w:keepNext/><w:keepLines/><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="2" w:color="1F3A4D"/></w:pBdr><w:spacing w:before="360" w:after="120"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:bCs/><w:color w:val="1F3A4D"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
  <w:pPr><w:keepNext/><w:keepLines/><w:tabs><w:tab w:val="right" w:pos="${TEXT_W}"/></w:tabs><w:spacing w:before="280" w:after="80"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:bCs/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr></w:style>
</w:styles>`;

/* ---------------------------- the paper ---------------------------- */
const marksText = m => { const n = +m || 0; return (Math.round(n * 2) / 2) + (n === 1 ? " mark" : " marks"); };
const qHeading = q => { const m = String(q || "").match(/^Q(?:uestion)?\s*(.+)$/i); return "Question " + (m ? m[1] : q); };
const partLabel = c => (c.sub ? "(" + c.sub + ")" : "") + (c.subpart ? "(" + c.subpart + ")" : "");
const stop = t => String(t || "").trim().replace(/[.\s]+$/, "");

function exampleFor(R, c, libs){
  const s = R.strands.find(x => x.id === c.strand);
  if(!s || !s.library) return "";
  const L = (libs || []).find(x => x.id === s.library.set);
  const e = L && L.strands.find(x => x.id === s.library.strand);
  const b = e && e.bands[(+c.band || 1) - 1];
  return (b && b.eg) || "";
}

function documentXML(R, opts){
  const libs = opts.libraries || [];
  const body = [];
  const total = R.criteria.reduce((t, c) => t + (+c.max || 0), 0);
  body.push(para([run(R.title || "Untitled")], {style: "Title"}));
  const sub = [R.eyebrow || R.context, R.task && R.task !== R.title ? R.task : ""].filter(Boolean).join(" · ");
  if(sub) body.push(para([run(sub, {color: "5A5A5A"})], {after: 200}));
  /* name / class / date on drawn tab leaders, never typed underscores */
  body.push(para([run("Name: "), run("", {tab: true}), run("   Class: "), run("", {tab: true}), run("   Date: "), run("", {tab: true})],
    {tabs: [{pos: 5600, leader: "underscore"}, {pos: 7900, leader: "underscore"}, {pos: TEXT_W, leader: "underscore"}], before: 120, after: 240}));
  body.push(para([run("Draft question paper from the rubric builder. ", {b: true, sz: 18}),
    run("Each question is set out to match the rubric: one part for each band it assesses. Replace every [Write the question here] with your question, then delete the grey “Assesses” lines and the highlighted examples before printing.", {sz: 18})],
    {fill: "F2F2F2", after: 240}));

  const parts = R.parts || [];
  const crit = R.criteria.slice();
  /* section headings only when the paper has more than one section, or a named one */
  const showParts = parts.length > 1 || (parts[0] && parts[0].name && parts[0].name !== "Part " + parts[0].id);
  let lastPart = null, i = 0;
  while(i < crit.length){
    const c0 = crit[i];
    if(showParts && c0.part !== lastPart){
      const p = parts.find(x => x.id === c0.part);
      const pm = crit.filter(c => c.part === c0.part).reduce((t, c) => t + (+c.max || 0), 0);
      body.push(para([run(p ? p.name : "Part " + c0.part), run(" (" + marksText(pm) + ")", {color: "5A5A5A"})], {style: "Heading1"}));
      lastPart = c0.part;
    }
    /* one question: consecutive rows with the same number in the same section */
    let j = i; while(j < crit.length && crit[j].q === c0.q && crit[j].part === c0.part) j++;
    const rows = crit.slice(i, j), qm = rows.reduce((t, c) => t + (+c.max || 0), 0);
    body.push(para([run(qHeading(c0.q)), run("", {tab: true}), run(marksText(qm), {color: "5A5A5A", sz: 20})], {style: "Heading2"}));
    rows.forEach(c => {
      const lab = rows.length > 1 || c.sub || c.subpart ? partLabel(c) : "";
      body.push(para([
        run(lab, {b: true}), lab ? run("", {tab: true}) : "",
        run("[Write the question here]", {color: "7F7F7F"}),
        /* a one-part question already shows its marks in the heading */
        rows.length > 1 ? run("", {tab: true}) : "", rows.length > 1 ? run(marksText(c.max), {color: "5A5A5A", sz: 20}) : ""
      ], {tabs: [{pos: INDENT}, {pos: TEXT_W, val: "right"}], left: INDENT, hanging: lab ? INDENT : 0, keepNext: true, before: 120, after: 40}));
      const s = R.strands.find(x => x.id === c.strand);
      const what = [];
      if(c.label) what.push(run("Asks for: ", {b: true, sz: 18, color: "5A5A5A"}), run(stop(c.label) + ". ", {sz: 18, color: "5A5A5A"}));
      if(s){
        const b = +c.band || 1, band = (s.bands[b - 1] || {}).d || "";
        what.push(run("Assesses: ", {b: true, sz: 18, color: "5A5A5A"}),
          run((band ? stop(band) + ". " : "") + "Band " + b + (R.bands && R.bands[b - 1] ? " · " + R.bands[b - 1] : "") + " — " + (s.name || "strand " + s.id) + (s.code ? " (" + s.code + ")" : ""), {sz: 18, color: "5A5A5A"}));
      } else what.push(run("Not on the rubric: ", {b: true, sz: 18, color: "5A5A5A"}), run("marked, but not counted towards a band.", {sz: 18, color: "5A5A5A"}));
      body.push(para(what, {left: INDENT, keepNext: true, after: 40}));
      const eg = exampleFor(R, c, libs);
      body.push(para([run("Example: " + (eg || (s ? "write a simple example of a question at this band here." : "write a simple example here.")), {i: true, fill: EXAMPLE_FILL})],
        {left: INDENT, after: 200}));
    });
    i = j;
  }
  body.push(para([run("Total: " + marksText(total), {b: true})], {jc: "right", before: 240}));
  if(R.attribution) body.push(para([run(R.attribution, {sz: 16, color: "7F7F7F"})], {before: 240}));
  return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="${W}" xmlns:r="${R_NS}"><w:body>${body.join("")}<w:sectPr><w:pgSz w:w="${PAGE_W}" w:h="${PAGE_H}"/><w:pgMar w:top="${MARGIN}" w:right="${MARGIN}" w:bottom="${MARGIN}" w:left="${MARGIN}" w:header="567" w:footer="567" w:gutter="0"/></w:sectPr></w:body></w:document>`;
}

function build(rubric, opts = {}){
  const Rb = rubric;
  const title = xe(Rb.title || "Question paper");
  return zip([
    {name: "[Content_Types].xml", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>`},
    {name: "_rels/.rels", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>`},
    {name: "docProps/core.xml", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>${title}</dc:title><dc:creator>Rubric builder</dc:creator></cp:coreProperties>`},
    {name: "word/_rels/document.xml.rels", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>`},
    {name: "word/styles.xml", data: STYLES},
    {name: "word/document.xml", data: documentXML(Rb, opts)}
  ]);
}

window.RubricDocx = {build, zip, crc32, documentXML: (r, o) => documentXML(r, o || {})};
})();
