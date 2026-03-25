#!/usr/bin/env node
// https://vector-graph.com
// npm install jsdom vector-graph
import { JSDOM } from "jsdom";
import graph from "vector-graph";

// Make some of these variable accessible from anywhere
const dom = new JSDOM();
global.window = dom.window;
global.document = window.document;
global.DOMParser = window.DOMParser;

// Render the HTML to SVG
const svg = graph(`
<vector-graph id="basics" units>
</vector-graph>
`);

console.log(svg);
