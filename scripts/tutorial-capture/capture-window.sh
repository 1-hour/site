#!/usr/bin/env bash
# Capture the frontmost real macOS window; never render a replacement terminal/UI.
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "usage: $0 <output.png>" >&2
  exit 2
fi

OUTPUT=$1
mkdir -p "$(dirname "$OUTPUT")"
BOUNDS=$(/usr/bin/osascript <<'APPLESCRIPT'
tell application "System Events"
  tell first process whose frontmost is true
    if (count of windows) is 0 then error "The frontmost application has no window"
    set frontWindow to front window
    set {windowX, windowY} to position of frontWindow
    set {windowWidth, windowHeight} to size of frontWindow
  end tell
end tell
return (windowX as text) & "," & (windowY as text) & "," & (windowWidth as text) & "," & (windowHeight as text)
APPLESCRIPT
)
/usr/sbin/screencapture -x -R"$BOUNDS" "$OUTPUT"
/usr/bin/shasum -a 256 "$OUTPUT"
