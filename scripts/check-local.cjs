const fs = require('node:fs');
const {spawnSync,execFileSync} = require('node:child_process');
const assert = require('node:assert/strict');
for (const slug of ['git-basics','codex-cli-basics','claude-code-basics','opencode-basics','agent-skills-basics','mcp-server-basics','ai-agent-development','cloudflare-workers']) {
  const cwd = fs.mkdtempSync(require('node:path').join(require('node:os').tmpdir(),'guide-'));
  const write = (name,text)=>fs.writeFileSync(`${cwd}/${name}`,text);
  const git = (...args)=>execFileSync('git',args,{cwd});
  const read = lang=>JSON.parse(fs.readFileSync(`out/agents/${slug}.${lang}.json`)).challenge.localTest;
  const test = read('en');
  assert.deepEqual(test,read('zh'));
  write('verify.cjs',test.source);
  function run(status) {
    const result = spawnSync(process.execPath,['--test','verify.cjs'],{cwd,encoding:'utf8',timeout:20000});
    assert.equal(result.status,status,result.stdout+result.stderr);
  }
  if(slug==='git-basics') {
    git('init','-q','-b','main');
    git('config','user.name','Test');
    git('config','user.email','test@example.org');
    write('notes.txt','draft\n'); git('add','notes.txt'); git('commit','-qm','draft');
    git('switch','-qc','release'); write('notes.txt','ready\n'); git('commit','-qam','ready');
    git('switch','-q','main'); run(1);
    git('merge','--no-ff','release','-m','release'); run(0);
    write('notes.txt','wrong'); run(1);
  } else if(slug.startsWith('codex')) {
    for(const op of ['||','??']) {
      write('timer.cjs',`module.exports = minutes => minutes ${op} 30`);
      run(op==='??'?0:1);
    }
  } else if(slug.startsWith('opencode')) {
    write('price.cjs','module.exports=x=>x||99'); run(1);
    write('price.cjs','module.exports=x=>x??99'); run(0);
  } else if(slug.startsWith('agent-skills')) {
    for(const lang of ['zh','en']) {
      const skill=fs.readFileSync(`content/tutorials/${slug}/${lang}.mdx`,'utf8').split("'EOF2'\n")[1].split('\nEOF2')[0];
      write('SKILL.md',skill); run(0);
      for(const word of ['name:', 'permission','Negative example']) {
        write('SKILL.md',skill.replace(word,'')); run(1);
      }
    }
  } else if(['ai-agent-development','cloudflare-workers'].includes(slug)) {
    for(const lang of ['zh','en']) {
      const blocks=id=>fs.readFileSync(`content/tutorials/${id}/${lang}.mdx`,'utf8').split('```js\n').slice(1).map(x=>x.split('```')[0]);
      const [policy,agent]=blocks('ai-agent-development');
      write('policy.mjs',policy);
      if(slug==='ai-agent-development') {
        write('server.cjs',blocks('mcp-server-basics')[0]);
        write('agent.cjs',agent); run(0);
        write('agent.cjs',agent.replace('observation=result.content[0].text','observation=undefined')); run(1);
      } else {
        const [worker]=blocks(slug);
        write('worker.mjs',worker); run(0);
        write('worker.mjs',worker.replace("request.method!=='GET'",'false')); run(1);
      }
    }
  } else if(slug.startsWith('mcp')) {
    for(const lang of ['zh','en']) {
      const server=fs.readFileSync(`content/tutorials/${slug}/${lang}.mdx`,'utf8').split('```js\n')[1].split('```')[0];
      write('server.cjs',server); run(0);
      write('server.cjs',server.replace('a+b','a-b')); run(1);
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
