// Run with Node.js >=18: node protipriklad.js
"use strict";
// Exact integer weights: P(same)=3/4, P(flip)=1/4; input and masks uniform.
function table(mode) {
  const count = [[0, 0], [0, 0]];
  for (const x of [0, 1]) for (const flip of [0, 1])
    for (const a of [0, 1]) for (const b of [0, 1]) {
      const y = x ^ flip;
      const left = mode === "none" ? 0 : a;
      const right = mode === "none" ? 0 : mode === "independent" ? b : a;
      const u = x ^ left, v = y ^ right;
      if ((u ^ left) !== x || (v ^ right) !== y) throw new Error("Not invertible");
      count[u][v] += flip ? 1 : 3;
    }
  const n = count.flat().reduce((s, z) => s + z, 0);
  let mi = 0;
  for (const u of [0, 1]) for (const v of [0, 1]) {
    const z = count[u][v];
    if (z) mi += z / n * Math.log2(z * n /
      ((count[u][0] + count[u][1]) * (count[0][v] + count[1][v])));
  }
  return {count, totalWeight:n, mutualInformationBits:mi, exactRecovery:true};
}
const result = {
  noMask: table("none"),
  withinLineOrAcrossWithGlobalMask: table("shared"),
  acrossWithIndependentLineMasks: table("independent")
};
if (!(result.withinLineOrAcrossWithGlobalMask.mutualInformationBits > 0) ||
  result.acrossWithIndependentLineMasks.mutualInformationBits !== 0)
  throw new Error("Prespecified contrast failed");
console.log(JSON.stringify(result, null, 2));
