const fs = require('node:fs');
const {spawnSync,execFileSync} = require('node:child_process');
const assert = require('node:assert/strict');
for (const slug of ['codex-cli-basics','claude-code-basics']) {
  const cwd = fs.mkdtempSync(require('node:path').join(require('node:os').tmpdir(),'guide-'));
  const write = (name,text)=>fs.writeFileSync(`${cwd}/${name}`,text);
  const git = (...args)=>execFileSync('git',args,{cwd});
  const read = lang=>JSON.parse(fs.readFileSync(`out/agents/${slug}.${lang}.json`)).challenge.localTest;
  const test = read('en');
  assert.deepEqual(test,read('zh'));
  write('verify.cjs',test.source);
  function run(status) {
    const result = spawnSync(process.execPath,['--test','verify.cjs'],{cwd,encoding:'utf8'});
    assert.equal(result.status,status,result.stdout+result.stderr);
  }
  if(slug.startsWith('codex')) {
    for(const op of ['||','??']) {
      write('timer.cjs',`module.exports = minutes => minutes ${op} 30`);
      run(op==='??'?0:1);
    }
  } else {
    git('init','-q');
    write('.gitignore','.env\n');
    git('add','.gitignore');
    git('-c','user.name=Test','-c','user.email=test@example.org','commit','-qm','fixture');
    run(0);
    write('.gitignore','!.env\n'); run(1);
    write('.gitignore','.env\n'); write('.env','dummy'); git('add','-f','.env'); run(1);
  }
  console.log(slug,'PASS');
}
