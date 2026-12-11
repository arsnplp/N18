#!/usr/bin/env node
/**
 * Générateur de la liste du blog + du sitemap (même principe que fpnuisible).
 *
 * Lit chaque article blog/<slug>.html, en extrait le bloc <!-- CARD {json} -->
 * placé dans le <head>, puis régénère :
 *   - les cartes de blog/index.html (entre les marqueurs BLOG:AUTO)
 *   - les <url> d'articles de sitemap.xml (entre les marqueurs BLOG:AUTO)
 * Articles triés du plus récent au plus ancien (champ "date").
 * Un article sans bloc CARD, ou dont le titre contient "[", est ignoré.
 *
 * Usage (depuis le dossier N18) : node tools/build-blog.mjs
 * Note : python3 tools/build_seo.py fait la même chose pour les articles de
 * tools/blog_articles.py ; ce script sert aux articles écrits à la main.
 */
import { readFileSync, writeFileSync, readdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const BLOG_DIR = join(ROOT, "blog");
const INDEX = join(BLOG_DIR, "index.html");
const SITEMAP = join(ROOT, "sitemap.xml");
const BASE = readFileSync(join(ROOT, "tools", "seo_data.py"), "utf8").match(/^BASE = "([^"]+)"/m)[1];

const MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"];
const dateH = (iso) => { const [y, m, d] = iso.split("-").map(Number); return `${d === 1 ? "1er" : d} ${MOIS[m - 1]} ${y}`; };
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;");

const articles = [];
for (const f of readdirSync(BLOG_DIR)) {
  if (!f.endsWith(".html") || f === "index.html" || f.startsWith("_")) continue;
  const html = readFileSync(join(BLOG_DIR, f), "utf8");
  const m = html.match(/<!--\s*CARD\s*([\s\S]*?)-->/);
  if (!m) { console.log(`  · ignoré (pas de bloc CARD) : blog/${f}`); continue; }
  let card;
  try { card = JSON.parse(m[1].trim()); } catch (e) { console.error(`  ✗ CARD invalide dans blog/${f} : ${e.message}`); process.exitCode = 1; continue; }
  if (String(card.title).includes("[")) { console.log(`  · ignoré (modèle non rempli) : blog/${f}`); continue; }
  for (const k of ["title", "teaser", "tag", "date", "image", "imageAlt", "imageW", "imageH"]) {
    if (card[k] === undefined) { console.error(`  ✗ champ CARD manquant "${k}" dans blog/${f}`); process.exitCode = 1; }
  }
  card.slug = f.replace(/\.html$/, "");
  articles.push(card);
}
articles.sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : a.title.localeCompare(b.title)));
if (!articles.length) { console.error("Aucun article valide trouvé."); process.exit(1); }

const cards = articles.map((a) => `        <a class="billet" href="../blog/${a.slug}.html">
          <span class="billet__img"><img src="../${a.image}" alt="${esc(a.imageAlt)}" loading="lazy" width="${a.imageW}" height="${a.imageH}"></span>
          <span class="billet__meta"><span class="billet__tag">${a.tag}</span> <time datetime="${a.date}">${dateH(a.date)}</time></span>
          <span class="billet__titre">${a.title}</span>
          <span class="billet__chapo">${esc(a.teaser)}…</span>
          <span class="billet__lire">Lire l’article →</span>
        </a>`).join("\n");

const urls = articles.map((a) => `  <url>
    <loc>${BASE}/blog/${a.slug}.html</loc>
    <lastmod>${a.date}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>`).join("\n");

function remplace(file, inner, indent) {
  const src = readFileSync(file, "utf8");
  const re = /(<!-- BLOG:AUTO-START -->)[\s\S]*?(<!-- BLOG:AUTO-END -->)/;
  if (!re.test(src)) { console.error(`  ✗ marqueurs BLOG:AUTO absents de ${file}`); process.exit(1); }
  const out = src.replace(re, `$1\n${inner}\n${indent}$2`);
  if (out !== src) writeFileSync(file, out);
  return out !== src;
}
const c1 = remplace(INDEX, cards, "        ");
const c2 = remplace(SITEMAP, urls, "  ");
console.log(`\n✅ ${articles.length} articles : ${articles.map((a) => a.slug).join(", ")}`);
console.log(`   blog/index.html ${c1 ? "mis à jour" : "déjà à jour"} · sitemap.xml ${c2 ? "mis à jour" : "déjà à jour"}`);
