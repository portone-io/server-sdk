// changesets only bumps package.json files. The Python SDK's real version lives in
// pyproject.toml (and uv.lock mirrors it), so copy python/package.json's version there.
import { readFileSync, writeFileSync } from "node:fs";

const { version } = JSON.parse(readFileSync("python/package.json", "utf8"));

for (const [path, pattern, replacement] of [
	["python/pyproject.toml", /^version = ".*"$/m, `version = "${version}"`],
	[
		"python/uv.lock",
		/(\nname = "portone-server-sdk"\nversion = )".*"/,
		`$1"${version}"`,
	],
]) {
	const text = readFileSync(path, "utf8");
	if (!pattern.test(text)) throw new Error(`${path}: version line not found`);
	writeFileSync(path, text.replace(pattern, replacement));
}
