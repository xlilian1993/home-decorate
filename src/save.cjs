const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const [modelPath, htmlPath, pixelsPath] = process.argv.slice(2);
const renderer = fs.readFileSync(path.join(__dirname, 'render.js'), 'utf8');
const template = fs.readFileSync(path.join(__dirname, 'ui.html'), 'utf8');
const model = fs.readFileSync(modelPath, 'utf8');
const html = template.replace('RENDER', () => renderer).replace('MODEL', () => model);
fs.writeFileSync(htmlPath, html);

const render = vm.runInNewContext(renderer + '\nrender');
const pixels = render(JSON.parse(model), 1500, 1200);
fs.writeFileSync(pixelsPath, Buffer.from(pixels));
