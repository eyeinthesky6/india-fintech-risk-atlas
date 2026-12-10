import { readFileSync } from 'node:fs';
import { unsealReport } from '../workers/report-triage/src/report-envelope.js';

try {
  const envelope = readFileSync(0, 'utf8').trim();
  const report = await unsealReport(envelope, process.env.ATLAS_TRIAGE_ENVELOPE_KEY);
  process.stdout.write(JSON.stringify(report));
} catch {
  process.exitCode = 2;
}
