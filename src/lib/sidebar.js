import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import YAML from 'yaml';

const ROOT_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const DOCS_DIR = path.join(ROOT_DIR, 'src', 'content', 'docs');
const TAXONOMY_PATH = path.join(ROOT_DIR, 'src', 'taxonomy.json');

const OVERVIEW_PRIORITY = new Map([
  ['index', 0],
  ['upi-ecosystem', 1],
  ['card-ecosystem', 1],
  ['risk-stack-playbook', 2],
  ['operator-insights', 3],
  ['coverage', 4],
]);

const POLICY_SLUGS = new Set(['sources', 'glossary']);

function parseFrontmatter(filePath) {
  const raw = fs.readFileSync(filePath, 'utf8');
  const match = raw.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return {};
  return YAML.parse(match[1]) ?? {};
}

function recordOrderKey(recordId) {
  if (!recordId) return Number.MAX_SAFE_INTEGER;
  if (recordId.endsWith('-OVERVIEW')) return 0;
  const num = recordId.match(/-(\d+)$/);
  return num ? Number(num[1]) : Number.MAX_SAFE_INTEGER - 1;
}

function compareEntries(a, b) {
  const aOverview = OVERVIEW_PRIORITY.get(a.baseName) ?? 50;
  const bOverview = OVERVIEW_PRIORITY.get(b.baseName) ?? 50;
  if (aOverview !== bOverview) return aOverview - bOverview;

  const aPolicy = POLICY_SLUGS.has(a.baseName) ? 1 : 0;
  const bPolicy = POLICY_SLUGS.has(b.baseName) ? 1 : 0;
  if (aPolicy !== bPolicy) return aPolicy - bPolicy;

  const aRec = recordOrderKey(a.recordId);
  const bRec = recordOrderKey(b.recordId);
  if (aRec !== bRec) return aRec - bRec;

  return a.label.localeCompare(b.label);
}

/**
 * Build Starlight sidebar sections for every product in src/taxonomy.json.
 * New Markdown/MDX records are grouped automatically by frontmatter `theme`.
 */
export function buildProductSidebars() {
  const taxonomy = JSON.parse(fs.readFileSync(TAXONOMY_PATH, 'utf8'));
  const themeEntries = Object.entries(taxonomy.themes || {});
  const sections = [];

  for (const [productKey, productLabel] of Object.entries(taxonomy.products || {})) {
    const productDir = path.join(DOCS_DIR, productKey);
    if (!fs.existsSync(productDir)) continue;

    const files = fs
      .readdirSync(productDir, { withFileTypes: true })
      .filter((entry) => entry.isFile() && /\.(md|mdx)$/i.test(entry.name));

    if (files.length === 0) continue;

    const grouped = new Map();
    for (const file of files) {
      const baseName = file.name.replace(/\.(md|mdx)$/i, '');
      const fm = parseFrontmatter(path.join(productDir, file.name));
      const slug = baseName === 'index' ? productKey : `${productKey}/${baseName}`;
      const theme = fm.theme || (POLICY_SLUGS.has(baseName) ? 'policy' : 'overview');

      if (!grouped.has(theme)) grouped.set(theme, []);
      grouped.get(theme).push({
        baseName,
        slug,
        label: fm.sidebar?.label || fm.title || baseName,
        recordId: fm.recordId,
      });
    }

    const themeGroups = [];
    for (const [themeKey, themeLabel] of themeEntries) {
      const entries = grouped.get(themeKey);
      if (!entries?.length) continue;
      entries.sort(compareEntries);
      themeGroups.push({
        label: themeLabel,
        items: entries.map(({ label, slug }) => ({ label, slug })),
      });
    }

    // Include any theme not explicitly listed in taxonomy.themes at the end
    for (const [themeKey, entries] of grouped.entries()) {
      if (taxonomy.themes?.[themeKey]) continue;
      entries.sort(compareEntries);
      themeGroups.push({
        label: themeKey,
        items: entries.map(({ label, slug }) => ({ label, slug })),
      });
    }

    // Keep single-theme early rails (e.g., Cards with 1 doc) flat until more themes are added
    if (themeGroups.length === 1) {
      sections.push({
        label: productLabel,
        items: themeGroups[0].items,
      });
    } else {
      sections.push({
        label: productLabel,
        items: themeGroups,
      });
    }
  }

  return sections;
}
