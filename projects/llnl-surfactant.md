# Surfactant: build a software bill of materials from files (LLNL)

**What it is:** a Python tool that walks a folder of software (an unpacked installer, a firmware image, a set of binaries), identifies each file, pulls "surface-level" metadata from it without running it, and writes a software bill of materials (SBOM). [KNOWN: README]
**Repo:** https://github.com/llnl/Surfactant, pinned at `171975fb0c21ee81075ff3b6680798b58b05904d` (2026-11-23). 44 stars on 2026-11-24. We ran PyPI version 0.0.0rc18.
**License:** MIT. [KNOWN]
**Level:** beginner to intermediate. **Mac fit:** native; Mach-O support needs the `macho` extra. [KNOWN: README] We ran it on Apple Silicon. **Lanes:** cyber, software.

## Why it's special

Most SBOM tools read package manager files (like `requirements.txt`). Surfactant reads the *binaries themselves*, which is what you need when you've been handed a device or an installer with no source. Its default SBOM format is called "cytrics", which points to DOE's CyTRICS supply chain program that ORNL also works on. [KNOWN: format name in source; INFERRED: program link] See [real-world/](../real-world/README.md).

## How it works (the mechanism)

The source tree is a pipeline of plugins: [KNOWN: surfactant/ tree]

1. **filetypeid/**: guess each file's type by extension, magic bytes and hex signatures.
2. **infoextractors/**: one module per format (ELF, PE, Mach-O, Java, JavaScript, RPM, OLE, Docker images, compressed archives) pulls metadata like architecture, linked libraries and signatures.
3. **relationships/**: link files together (this binary uses that library).
4. **output/**: write the SBOM (its own "cytrics" JSON, or CSV and other formats via plugins).

New formats are added as plugins, so the core stays small. [KNOWN: plugin hooks like `read_sbom` and `short_name` in `input_readers/cytrics_reader.py`]

## What we saw when we ran it (2026-11-24)

We copied three macOS system binaries (`ls`, `cat`, `zip`) into a folder and ran `surfactant generate <folder> sbom.json`. It finished in about 3 seconds. [KNOWN: our run]

- It produced 3 software entries with SHA-1, SHA-256 and MD5 hashes and file size.
- For each binary it found **two** architecture slices, X86_64 and ARM64. These are "universal" binaries that run on Intel and Apple Silicon Macs.
- It recorded the build platform (macOS, minimum OS 26.6.0), the linker version, the code signature location, and one dependency: `/usr/lib/libSystem.B.dylib`.
- **The limit we hit:** the relationships list came out empty, and `/usr/lib/libSystem.B.dylib` doesn't exist as a file on disk. Modern macOS keeps system libraries inside a shared cache instead of as separate files, so Surfactant can name the dependency but can't link it to anything it scanned. [KNOWN: our run and `ls`; INFERRED: the shared cache explanation]
- Name, version and vendor were empty. That's expected for "surface-level" metadata from bare system binaries. [INFERRED]

## Try it

1. `pipx install "surfactant[macho]"` (or `uv tool run --from "surfactant[macho]" surfactant ...`).
2. Generate an SBOM for a Linux folder in your Parrot VM, like `/usr/sbin`. Do the relationships fill in there, where libraries are real files?
3. Compare with Lab 12's supply chain checks: what does an SBOM catch that a secrets scan doesn't?

## Watch out

- It warns about optional databases and RAR support on first run; that's normal. [KNOWN: our run]
- Only scan software you own or have the right to analyze.

## Sources

- https://github.com/llnl/Surfactant
- https://surfactant.readthedocs.io/en/latest/
- https://pypi.org/project/surfactant/
