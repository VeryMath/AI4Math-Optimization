import { Plugin } from "@opencode/plugin";
import { execFile } from "node:child_process";
import { existsSync, readFileSync, realpathSync } from "node:fs";
import { dirname, isAbsolute, join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { promisify } from "node:util";

const execute = promisify(execFile);
const ownRoot = realpathSync(resolve(dirname(fileURLToPath(import.meta.url)), "../.."));

function isInside(root, path) {
  const rel = relative(root, path);
  return rel !== ".." && !rel.startsWith(".." + sep) && !isAbsolute(rel);
}

function readSource(root) {
  if (typeof root !== "string" || !isAbsolute(root)) {
    throw new Error("VeryMath repositoryRoots entries must be absolute paths");
  }
  const real = realpathSync(root);
  const manifest = JSON.parse(readFileSync(join(real, "scripts/skill-version.json"), "utf8"));
  if (!/^VeryMath\/[A-Za-z0-9_.-]+$/.test(manifest.repository)) {
    throw new Error("Expected a trusted VeryMath repository");
  }
  return { root: real, manifest };
}

async function runCheck(source, skill, python, taskDirectory) {
  const args = ["-B", join(source.root, "scripts/check_skill_version.py"),
    "--skill", skill];
  if (taskDirectory) args.push("--task-dir", taskDirectory);
  let stdout;
  try {
    ({ stdout } = await execute(python, args, {
      cwd: source.root, encoding: "utf8", timeout: 120000, maxBuffer: 1024 * 1024,
    }));
  } catch (error) {
    if (error.code === 3 && typeof error.stdout === "string") {
      stdout = error.stdout;
    } else {
      return { status: "unknown", pinned: false,
        reason: "Version checker failed: " + String(error.message) };
    }
  }
  return JSON.parse(stdout);
}

export default Plugin.define({
  id: "verymath.skill-version",
  async setup(ctx) {
    const configured = ctx.options.repositoryRoots ?? [];
    if (!Array.isArray(configured)) throw new Error("repositoryRoots must be an array");
    const sources = [...new Set([ownRoot, ...configured])].map(readSource);
    const taskDirectory = ctx.options.taskDirectory;
    if (taskDirectory !== undefined &&
        (typeof taskDirectory !== "string" || !isAbsolute(taskDirectory))) {
      throw new Error("taskDirectory must be an absolute path for the current research task");
    }
    const python = ctx.options.python ?? (process.platform === "win32" ? "python" : "python3");
    if (typeof python !== "string" || !python) throw new Error("Invalid Python executable");
    await ctx.tool.hook("execute.after", async event => {
      if (event.tool !== "skill" || event.status !== "completed") return;
      const output = event.result.output;
      if (!output || typeof output.directory !== "string" ||
          typeof output.content !== "string" || !isAbsolute(output.directory)) return;
      const candidate = join(output.directory, "SKILL.md");
      if (!existsSync(candidate)) return;
      const file = realpathSync(candidate);
      const source = sources.find(item => isInside(item.root, file) &&
        Object.hasOwn(item.manifest.skills, relative(item.root, file).split(sep).join("/")));
      if (!source) return;
      const result = await runCheck(source, file, python, taskDirectory);
      const note = "\n\n[VeryMath version check]\n" + JSON.stringify(result) +
        "\nFollow the Skill Version Check instructions; never update without user approval. " +
        "If no task directory was configured, record the selected version using --task-dir.";
      const current = event.result.content;
      event.result = {
        ...event.result,
        output: { ...output, content: output.content + note },
        content: Array.isArray(current) ? [...current, { type: "text", text: note }] :
          (typeof current === "string" ? current : output.content) + note,
        metadata: { ...event.result.metadata, verymathVersion: result.status },
      };
    });
  },
});
