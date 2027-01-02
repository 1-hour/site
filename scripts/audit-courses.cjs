// Run from root after pnpm build. Static checks only; never run lesson code.
const fs = require('node:fs');
const assert = require('node:assert/strict');
const {Script} = require('node:vm');
const files = fs.readdirSync('out/agents').filter(f=>f.endsWith('.zh.json'));
// The January 2 quality set includes the nine bilingual AI/agent courses,
// including LangChain added during the January 1 content pass.
assert.equal(files.length,9);
for (const file of files) {
  const slug=file.slice(0,-8);
  let baseline;
  for (const lang of ['zh','en']) {
    console.log(slug,lang);
    const a=require(`../out/agents/${slug}.${lang}.json`);
    const md=fs.readFileSync(`content/tutorials/${slug}/${lang}.mdx`,'utf8');
    assert.equal(a.slug,slug);
    assert.equal(a.locale,lang);
    assert.equal(a.duration,60);
    assert.ok(a.content.trim()===md.split('\n---\n').slice(1).join('\n---\n').trim(),'body');
    // Most lessons keep challenge as one-line JSON; LangChain uses readable
    // YAML mapping. The generated agent JSON remains the canonical parsed form.
    const inlineChallenge=md.match(/^challenge: (.*)$/m);
    if (inlineChallenge && inlineChallenge[1].trim())
      assert.deepEqual(a.challenge,JSON.parse(inlineChallenge[1]));
    assert.ok(a.challenge && typeof a.challenge==='object','challenge');
    const {prompt,checks,localTest}=a.challenge;
    assert.ok(prompt.trim() && checks.length && checks.every(c=>c.trim()));
    assert.equal(localTest.command,'node --test verify.cjs');
    new Script(localTest.source);
    const body=a.content.replace(/```[^]*?```/g,'');
    assert.match(body,/Node|前置|Prereq|准备|Setup|Install/i);
    for(const [,href] of body.matchAll(/\]\(([^)]+)\)/g)) {
      if(href.startsWith('/')) assert.ok(fs.existsSync('out'+href.split('#')[0]),href);
      else if(!href.startsWith('#')) assert.equal(new URL(href).protocol,'https:');
    }
    const times=[...body.matchAll(/^## (\d+)–(\d+)|<TimeBlock start="(\d+)" end="(\d+)"/gm)].map(m=>[+(m[1]??m[3]),+(m[2]??m[4])]);
    let last=0;
    for(const [start,end] of times){assert.ok(start===last && end>start);last=end;}
    assert.equal(last,60);
    if(baseline) assert.deepEqual(times,baseline);
    baseline=times;
  }
}
