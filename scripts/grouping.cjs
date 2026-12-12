// Evaluate the three-block expression of Tomar, Definition 8.1.
// The objective is invariant under permuting the three colours.
'use strict';
const assert = require('node:assert/strict');
const edges = [];
for (let i=0; i<5; ++i) {
  edges.push([i, (i+1)%5], [5+i, 5+(i+2)%5], [i, 5+i]);
}
const links = [];
for (let i=0; i<15; ++i) {
  for (let j=i+1; j<15; ++j) {
    if (edges[i].some(v => edges[j].includes(v))) links.push([i,j]);
  }
}
assert.equal(links.length, 30);
const colors = new Uint8Array(15);
let bestN=0, bestD=1, proper=0, witness, profile;
for (let code=0; code<3**14; ++code) {
  let k=code;
  for (let i=1; i<15; ++i) {
    colors[i]=k%3;
    k=Math.floor(k/3);
  }
  let x=0, y=0, z=0;
  for (const [i,j] of links) {
    const a=colors[i], b=colors[j];
    if (a===b) continue;
    if (a+b===1) x++;
    else if (a+b===2) y++;
    else z++;
  }
  if (x+y+z===30) proper++;
  const c=Math.min(x,y,z), s=x+y+z-c, t=x*y+y*z+z*x;
  const curved=c*s>t-c*s;
  const n=curved?t*t:s, d=curved?4*x*y*z:1;
  // All cross products are at most (3*30^2)^2 * (4*30^3) < 2^53.
  if (n*bestD > bestN*d) {
    bestN=n; bestD=d; witness=colors.join(''); profile=[x,y,z];
  }
}
assert.equal(proper,0);
assert.equal(3*bestN,64*bestD);
assert.equal(witness,'012221120200100');
assert.deepEqual(profile,[8,12,8]);
console.log(3**14, 'assignments fixing lab 0. Maximum 64/3 at', witness, profile);
