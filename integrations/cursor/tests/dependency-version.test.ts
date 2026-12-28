import { readFileSync } from "node:fs"
import { spawnSync } from "node:child_process"
import axios from "axios"
import { describe, expect, it } from "vitest"

describe("shipped dependency security", () => {
    it("locks an Axios version containing the GHSA-26pv-57r2-4g6r fix", () => {
        const lock = JSON.parse(readFileSync("package-lock.json", "utf8"))
        const version = lock.packages["node_modules/axios"].version as string
        const [major = 0, minor = 0] = version.split(".").map(Number)
        expect(major > 1 || (major === 1 && minor >= 22)).toBe(true)
        expect(axios.VERSION).toBe(version)
    })

    it("ships the patched Axios version and matching license notices in the CLI bundle", () => {
        const bundle = readFileSync("cursor-plugin/bin/cli.js", "utf8")
        expect(bundle).toContain(`var VERSION = "${axios.VERSION}"`)
        const notices = readFileSync("THIRD_PARTY_NOTICES", "utf8")
        expect(notices).toContain(`axios ${axios.VERSION} (MIT)`)
        expect(readFileSync("cursor-plugin/THIRD_PARTY_NOTICES", "utf8")).toBe(notices)
    })

    it("keeps plugin, package, and bundled CLI versions aligned", () => {
        const pkg = JSON.parse(readFileSync("package.json", "utf8"))
        const plugin = JSON.parse(readFileSync("cursor-plugin/.cursor-plugin/plugin.json", "utf8"))
        expect(plugin.version).toBe(pkg.version)
        const result = spawnSync(process.execPath, ["cursor-plugin/bin/cli.js", "--version"], { encoding: "utf8" })
        expect(result.status).toBe(0)
        expect(result.stdout.trim()).toBe(pkg.version)
    })
})
