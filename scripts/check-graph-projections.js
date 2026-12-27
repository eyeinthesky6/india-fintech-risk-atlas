import assert from 'node:assert/strict';
import fs from 'node:fs';

const data = JSON.parse(fs.readFileSync('dist/atlas-records.json', 'utf8'));

for (const pathname of ['', ...data.records.map((record) => record.slug)]) {
  const page = fs.readFileSync(`dist/${pathname ? pathname + '/' : ''}index.html`, 'utf8');
  assert.doesNotMatch(
    page,
    /<script\b[^>]*data-atlas-graph-payload/,
    `Graph UI payload should not be rendered on /${pathname}`,
  );
}

const recordIds = new Set(data.records.map((record) => record.recordId));
const connections = data.knowledgeGraph?.connections ?? {};
assert.deepEqual(
  new Set(Object.keys(connections)),
  recordIds,
  'Machine-readable knowledgeGraph must cover all canonical records',
);

console.log('Graph UI removed from site pages; machine-readable knowledgeGraph covers all canonical records.');
