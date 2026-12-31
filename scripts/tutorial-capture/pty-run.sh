#!/usr/bin/env bash
# Run a real command in a PTY and keep the transcript outside the public asset tree.
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "usage: $0 <private-transcript.log> <command> [args...]" >&2
  exit 2
fi

TRANSCRIPT=$1
shift
mkdir -p "$(dirname "$TRANSCRIPT")"
exec /usr/bin/script -q "$TRANSCRIPT" "$@"
