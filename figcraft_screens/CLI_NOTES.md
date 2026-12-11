# figcraft-cli notes (v0.20.0, verified)
Binary: fc/figcraft-<ver>-linux-x86_64/bin/figcraft-cli   (setup.sh downloads + sha256/GPG verifies it)
Script = JSON array of {"command": id, "params": {...}}; runs as ONE all-or-nothing step (any error rolls the whole script back).
Create doc: `run 00_init.json --out F`        (00_init.json renames page 1 to "PyLearn Screens")
Modify doc: `run S.json --in F --out F --in-place`   (--out is REQUIRED together with --in-place)
Render:     `render F -o out.png --scale 1 --no-system-fonts`   (crops to content bbox; page starts at first frame)
Info:       `info F --json`   (pages[0].topLevel = number of top-level frames)
Command list: `commands --json` (commands.json in repo copy) / `commands --filter node`
## node.create
{type: frame|rectangle|ellipse|vector|text|line..., x,y (relative to parent), width,height, name, text (for text), path (vector SVG path data),
 props: {any node.set key}, children: [node.create params w/o parent]}   -> one call builds a whole tree.
## Props that worked
fill "#hex"|"none" ; stroke "#hex"|"none", strokeWeight, strokeAlign "inside", per-side: strokeTopWeight/RightWeight/BottomWeight/LeftWeight
cornerRadius ; clip:true ; opacity ; dashes [..]
Text: fontFamily, fontWeight, fontSize, lineHeight ("115%" or px), letterSpacing ("4%"), textAlign, textCase "upper", textAutoResize ("height"|"widthAndHeight"), sizingH/sizingV (fixed|hug|fill)
Auto layout in props: layout "vertical"|"horizontal", gap, padding (n or [t,r,b,l]), mainAlign/crossAlign (min|center|max|spaceBetween), sizingH/V, minWidth.
  !! Do NOT pass layout/gap/padding on a frame you want free-form (layout:null + gap/padding = error "layout in the same call turns auto layout off") -> omit all three.
Shadow (CSS `box-shadow:0 4px 0 C`): props.effects=[{"type":"dropShadow","color":"#4099d6","offset":[0,4],"radius":0,"spread":0}]   (offset is an ARRAY, radius not blur)
Vector icon: {"type":"vector","path":"M..L..","props":{"stroke":c,"strokeWeight":w,"strokeCap":"round","strokeJoin":"round","fill":"none"}}; path coords are used as-is (pre-scale from the 24/32 viewBox yourself).
## Fonts (with --no-system-fonts only built-ins draw)
OK, no warning: Roboto, Inter, Open Sans, Source Sans 3, Liberation Sans, Liberation Mono, DejaVu Sans Mono.
NOT available (fallback + warning): DIN, Arimo, Roboto Mono, JetBrains Mono. Downloading fonts is off. No font-import command found.
DIN @font-face in index.css: din-light for weight 100-300, din-bold for 400-900 => every text >=400 is BOLD. fl.py forces wt 700 for that reason.
Chosen approximation: Roboto 700 (sans), Liberation Mono (code). Roboto is a bit wider than DIN; line wraps still matched on 01/02.

## Font custom
`text.loadFont` ada. Praktis: woff->ttf (fontTools) ke ~/.fonts, fc-cache -f, build & render TANPA --no-system-fonts. Family: DINNextRoundedLTW04-Bold, JetBrains Mono. TTF di fonts/.
