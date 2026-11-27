// news-image-20261127 entry (Node 22, standard library only).
//
// The entry image lives beside this file as entry.png. The program copies
// it to the output directory the grader provides. The copy is resolved
// against this file's own location, so the program works no matter which
// directory it is started from.
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(source, join(outDir, "entry.png"));
