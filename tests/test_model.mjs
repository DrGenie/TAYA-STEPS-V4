import fs from 'fs';
const m=JSON.parse(fs.readFileSync(new URL('../data/model.json', import.meta.url)));
if(!m.models?.youth || !m.models?.parent) throw new Error('Missing preference models');
if(m.meta.seed !== 240826) throw new Error('Unexpected simulation seed');
console.log('model checks passed');
