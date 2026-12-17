#!/usr/bin/env python3
"""Write the Node CSV-dedupe program (main.mjs text) to entry.txt."""
import os

PROGRAM = """import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
// Exact whole lines (no field parsing); header enters set first, so
// prints once unchanged. CRLF preserved; blank rows dedupe normally.
mkdirSync('/output',{recursive:true});
for(const name of readdirSync('/input')){
 if(!name.endsWith('.in'))continue;
 const lines=readFileSync('/input/'+name,'utf8').split('\\n');
 if(lines.at(-1)==='')lines.pop();// ignore one trailing empty line
 const seen=new Set(),out=[];
 for(const line of lines){
  const n=seen.size;seen.add(line);// size grows only if the line is new
  if(seen.size!==n)out.push(line);
 }
 writeFileSync('/output/'+name.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
}
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PROGRAM)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
