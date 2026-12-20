# codeguard CLI

Prebuilt `codeguard` binaries for macOS and Linux. This repository holds the releases and the
install script only.

## Install

```sh
curl -fsSL https://raw.githubusercontent.com/Merge-Freeze/rulebear-cli/main/install.sh | sh
```

The script downloads the binary for your system from the latest release, checks it against the
release checksums, and installs it to `~/.local/bin/codeguard`.

| Variable | Effect | Default |
| --- | --- | --- |
| `VERSION` | Release to install, such as `0.13.0` | latest |
| `INSTALL_DIR` | Directory for the binary | `~/.local/bin` |

Supported systems: macOS (Apple silicon and Intel) and Linux (x86_64 and arm64).

You can also download a binary and `checksums.txt` from the [releases page](../../releases).

## Use

```sh
codeguard --help
codeguard review
```

Documentation: <DOCS_URL>
