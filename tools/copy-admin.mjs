// Serves the admin editor from our own domain: copies it out of node_modules before a build.
import { cpSync, rmSync } from 'node:fs';
const from = 'node_modules/@sveltia/cms/dist';
const to = 'public/admin/vendor';
rmSync(to, { recursive: true, force: true });
cpSync(from, to, { recursive: true, filter: (p) => !/\.(map|mjs)$/.test(p) });
