# How the show is run

**Almost nobody operates these lights.** The laptop is left alone at the venue
and the show has to keep changing colour, movement and gobos by itself. Most of
what follows comes from that.

The exception is a handful of moments a night, when somebody who is *not* a
lighting operator walks up to the laptop because something happened: a speaker
climbs on stage, the room goes quiet, the last track needs everything at once.
The console is built for those two audiences and nobody else - see "The
console" below.

## Consequences for how the show is built

- **One thing to press.** `AUTO` is a Collection: the rig-wide colour wheel
  (`Rueda Colores`), the smoke timer (`Humo Auto`), the pixel groups' intensity
  (`Pixeles ON`), the panels' own cycle (`Ciclo Paneles Mixto`) and `Ciclo
  Energia` - the chaser that walks the night through its energy levels. Under
  them sit four floors (`Cabezas Suelo`, `Gobo Suelo`, `Prisma Suelo`, `Paneles
  Suelo`), so a pick that is released lands on a known look and not on
  whatever it left behind.
- **One fixture, one colour source.** RGB channels mix HTP, so a fixture told
  red by one function and blue by another comes out magenta, and a third source
  makes it white. So there is one wheel, and it carries the pixel groups with
  it: each step is `Rig X + Pixeles`, a scene for the fixtures plus a matrix in
  the same colour for the bars and another for the rings of the MAC WASH
  (`Lyres`). The wheel sits in `AUTO` and not inside an energy level: a level
  that owns a colour hands it back on every step, and two levels running at
  once put two colour sources on one fixture. Which is exactly what the old
  console let somebody press.
- **Nothing here is trusted to stay true by itself.** Every rule in this
  section is a rule `qlctool check` enforces over every button on the console -
  see [checks.md](https://github.com/spectalive/qlctool/blob/v0.2.7/docs/checks.md). The show ran on luck until it had one.
- **A fixture with no RGB has to be written to on purpose.** The four BEAM
  230W 7R carry their colour on a wheel, so every generator built on
  `color_scene_values` skipped them: it looks for a red channel and moves on.
  `Blanco Total` and the two flashes left them black - not dimmed, never
  written to - until they were given the wheel position nearest the colour plus
  their dimmer *and their shutter*, which is what `wheel_color_values` does.
- **A colour bank colours its whole group, wheels included.** The beams sit in
  the Cabezas group, so "the heads are red" has to reach them too; a bank that
  colours the fixtures with red channels and skips the four with a colour wheel
  leaves them on last night's magenta.
- **A fixture that animates itself is left to.** The four panels carry 42
  built-in effects behind a mode channel; under `AUTO` and the lively moments
  they run `Ciclo Paneles Mixto`: eight minutes of those effects, where they
  ignore red, green and blue anyway, then four in manual on the rig's colour.
  Every colour look drives the mode channel back to off, so anything that means
  to colour them can.
- **A group is a picture, not a container.** An RGBMatrix paints one grid
  across every head of a group, so two kinds of light in one group are two
  halves of one picture - and the half that occupies fewer columns is dark
  whenever the sweep is elsewhere. The two LED bars, the four wall panels, the
  moving heads, the PARs and the two MAC WASH rings each have their own group
  and their own grid, sized exactly to what is in it.
- **An effect gets time to finish.** An RGBMatrix walks a fixed number of
  frames that depends on the script and on the grid - a Fill over the
  eight-wide bars is eight of them, a Waves is twelve - so a matrix cycle holds
  each one for a full pass at its own speed rather than for a flat two seconds.
  Cutting a Fill in half is what made the bars light halfway, jump colour, and
  light halfway again all night.
- **The unattended cycle carries no strobe.** The `Strobe` matrices are still
  generated and still on the console; they are simply not among the steps of
  the `Ciclo Matrices` chasers. A strobe is a button somebody holds - the same
  rule the shutter strobes already followed - and six of them rotating through
  a cycle is what the room read as "the pixels are off half the time".
- **A matrix writes RGB and nothing else.** The HYULIGHTS panels keep a master
  dimmer on their first channel and a shutter on their fifth, and no matrix
  touches either. The rig-wide wheel used to open them by accident, on every
  step; taking those fixtures off the wheel took that away too and left them
  coloured and dark, lit only under a flat scene like `Flash 100%`. `Pixeles
  ON` holds their intensity open and carries no colour at all, and it travels
  everywhere the colour wheel travels - into `AUTO` and into every moment that
  runs it.
- **The night goes somewhere.** Every professional room is built as a handful
  of looks per energy level, and moves between them; strobes, fast movement,
  prism and big chases are held back for the peak, because a rig that spends
  everything in the first minute has nowhere to grow. `Ciclo Energia` steps
  `Nivel Ambiente` (4 min) -> `Nivel Fiesta` (8) -> `Nivel Peak` (40 s) ->
  `Nivel Fiesta Dinamico` (4), a wave rather than a ramp - Peak is a burst,
  because two continuous minutes of fast movement and prism stop reading as a
  peak at all. The colour bed, the pixels and the haze stay **outside** the
  cycle, which is what keeps a level change from blacking the room out. A level
  carries movement, gobos, prism, the dimmer programmes **and its own intensity
  base** (`Intensidad Ambiente` low, `Intensidad Total` full, `Intensidad Peak`
  under the two levels whose dimmers move; since 2026-08-27 the colour scenes
  own no dimmers, so a level change really is a brightness change) - never
  colour.
- **A level is not a button.** The four `Nivel ...` Collections
  are what the cycle steps; they have no button at all. Pressing one by hand
  gave that level two owners and left the other one running underneath, which
  is how the room ended up on every colour at once. What a person presses
  instead is a *moment*.
- **A moment is a takeover, not a layer.** `Momento Charla`, `Momento
  Tranquilo`, `Momento Fiesta` and `Momento Locura` each bring their own colour
  bed, because the console stops `AUTO` the instant one starts and gives the
  room back when `AUTO` is pressed again. `Charla` is the one with nothing
  moving in it: warm white, heads parked, no wheel, no matrix - the state where
  change is the enemy.
- **Ambiente is alive, slowly.** The first cut parked every head at centre for
  four minutes, and pressing AUTO looked dead - "el auto es eso, como el modo
  auto de las cabezas en si" (owner, 2026-08-27). `Movimientos Suaves` is the
  Collection that starts both slow chasers: `Suaves Washes` carries the wide
  wash shapes and `Suaves Beams` keeps the needles moving too. The gobo wheel
  is parked open, and the room sits on the low intensity base. Total stillness
  belongs to `Charla`, on purpose.
- **Movement is per optics family, on one clock.** A wash's soft wide beam and
  a 7R needle cannot share one geometry, so every shape is two sets of EFX, each
  at its own size. `Movimientos Cabezas` steps them together: eight figures
  (circle, eight, line, diamond, square, leaf, Lissajous and `Cascada Beams`),
  ten seconds each plus a five-second crossfade, washes and beams on the same
  figure at the same speed. The Peak pair `Rapidos Washes` / `Rapidos Beams`
  (`Movimientos Rapidos`) runs three times as fast, each family on its own
  chaser.
- **What a person would notice repeating is `RunOrder="Random"`:** the colour,
  gobo, panel-effect and matrix wheels, and the fast and slow movement. A fixed
  order reads as a loop within a couple of minutes when nobody is intervening.
  What runs in order does so on purpose: the energy cycle, the panels' two
  phases, the dimmer programmes, the prism dance and the eight head figures.
- **Smoke runs on its own timer** - a burst, then a long wait, forever - and is
  driven from nowhere else.
- **The rig changes colour together.** `Rueda Colores` is one wheel over every
  colour-capable fixture, not one wheel per group: three Random wheels never
  land on the same colour, and what the room saw was the heads on magenta while
  the PARs were on green. Most of its steps are the whole rig on one colour;
  five are the movers against everything else, so there is contrast on purpose
  rather than by drift.
- **The automatic colour has four modes, and only one runs** (owner,
  2026-09-22). `Colores completos` (`W`) is that wheel: the seventeen palette
  colours and the five contrasts. `Colores simples` (`C`) is the six primaries,
  one at a time. `Pastel tenue` (`L`) is the same seventeen colours blended 55%
  towards white, which the white emitter carries where a fixture has one.
  `Multicolor` (`R`) is the wild looks - every fixture its own colour, the
  four-colour deals - on a wheel of their own that no state starts: "solo por
  si acaso". The buttons sit in the JUGAR page's COLOR frame, which is solo, so
  choosing one stops the others.
- **No rotation steps white, and no rotation puts more than two colours on
  the room** (owner, 2026-09-22): "en directo se ve todo iluminado y queda
  horrible, luz blanca solo para blanco total". White is `Blanco Total`'s, the
  flashes' and the talk light's; the wheels, the per-group wheels, the mix
  wheels and the matrix cycles never land on it (`rule_wheel_white`), and the
  wheels a state runs stop at two colours per step (`rule_state_palette`).
- **Which two colours, and where, is the professionals' rule** (HARMAN's
  colour theory, in the brain's stage-lighting note). Complementary colours -
  amber over blue, yellow over blue, red over cyan, magenta over green, plus
  the show's own red over blue - go *between roles*: `Cabezas X / Resto Y`,
  the warm colour on the heads because warm dominates cool. Inside one wash,
  where the pools overlap and mix, only neighbours: red/yellow, amber/red,
  red/magenta, magenta/blue, cyan/blue, green/cyan, yellow/green, both ways
  round, which is what the per-group `Rueda Mezcla` steps. Opposites on one
  surface mix towards white (`rule_split_complementary`).
- **No state runs a matrix cycle.** A matrix paints its own group's colour, so
  a cycle per group desynchronises the rig again. Under `AUTO` the bars and the
  MAC WASH rings get their matrix from the wheel's own step (a Fill; a Waves on
  the contrasts), and `Ciclo Matrices BarrasLed` / `PAR` / `Lyres` are buttons
  on the library page.
- **The beams' colour comes from the same wheel.** They have no RGB, so a colour
  scene could not reach them and `Color Beam Animacion` - which started after
  the colour wheel and therefore won their one colour channel - had them on a
  colour of their own all night. The rig-wide scenes put that wheel on the
  position nearest the colour they paint (White, Yellow, Red, Blue, Green, UV,
  Orange, Pink). Since 2026-09-22 there is no beam-wheel button at all: it
  looked like an on/off switch and behaved like a colour pick ("el boton color
  beam parece un on of pero realmente cambia como la rueda", owner), so the
  beams simply follow the rig and key `C` went to the simple colour mode. The
  wheel's fifteen positions and its two rainbow spins stay as held picks on the
  CONTROL page.
- **A hue that travels reaches the beams through their own rainbow spin.** Both
  rainbows are EFX in RGB mode and an EFX cannot address a wheel, so each
  rainbow button is the EFX plus `Color Beam - Arcoiris (capa)`, which puts the
  7R colour wheel in its continuous rainbow range (128-191).
  `rule_colour_animation_wheel` is what keeps it that way.
- **Colour range comes from mixing.** The strongest looks in the hand-built show
  are two-colour: odd fixtures on one colour, even on the other ("Rojo / Azul"),
  stepped through by a mix wheel. Solid washes alone look thin.
- **The palette is the show's own.** 18 colours, mined from every RGB triple the
  hand-built scenes drive plus its matrix colours - which is why values like
  (255, 0, 100) and (160, 0, 255) are in it.

## The generated show

`qlctool newshow` builds all of it on the existing patch. Structure:

- Base looks: `Blanco Total`, `Todo Negro`, `Flash 100%`, `Flash 50%`, and
  `Pixeles ON` - the intensity of the pixel groups, whose colour is the
  wheel's. One
  white, not three: `Luces ON`, `Todo Blanco` and `Flash 100%` were all full
  white on the same fixtures, which is why nobody could say what the difference
  was - there was none. What is left is a latched work light (`Blanco Total`)
  and a held hit (`Flash 100%`)
- Rig-wide colour: a scene per colour over the whole patch (white excepted)
  and five movers-against-the-rest contrasts, on the Random `Rueda Colores`.
  The `Rig Multicolor` / `Rig 4 Colores` wild steps - every fixture its own
  palette colour, the pixel groups on one plain colour matrix beside them -
  rode that wheel until 2026-09-22 and are `Rueda Multicolor` now, a button
  no state starts ("los colores siguen siendo una feria", owner). The rainbow
  plasma the bars used to run under those steps went out the same day
  ("quitar multicolores muy feos")
- The panels' phase cycle, `Ciclo Paneles Mixto`: their own 41 programmes for
  eight minutes, then four in manual listening to the wheel's RGB - the wheel
  writes their colour on every step all night, the cycle only decides whether
  they are hearing it (one colour clock, one mode owner)
- Per fixture group: a bank of solid colours, 16 two-colour mixes (neighbours
  on the colour wheel, both ways round, plus the show's blue/red keys), a
  `Rueda Colores <group>` (every solid but white) and a `Rueda Mezcla <group>`,
  both Random
- Matrix effects per group (algorithm x colour) with a cycle chaser
- Movement per family: wash EFX and beam EFX per shape, stepped together by
  `Ciclo Movimientos Cabezas`, plus the slow pair for Ambiente and the fast pair
  for Peak - the speed lives on the EFX, not on the chaser that steps it. Four
  more figures are JUGAR picks that no cycle steps: `Ola Vertical`
  (the tilt wave - Line at width 0, Serial cascade), `Barrido Unison` (the
  synced push - every head in phase, the mirror making the sides meet), and
  the two beam rests, `Beams Abanico` (the fan) and `Beams Cruce` (the X).
  Since 2026-09-22 every shape carries every family - the beams gained `Square`
  and `Lissajous`, so no shape button leaves four heads standing - and every
  shape has three buttons: the phased one, a `Simultaneo` (all heads at phase
  0) and an `Alternado` (alternate heads running the figure backwards, which is
  "cada cabeza para un lado"). The cycle uses the `Simultaneo` ones, and both
  families take sixteen seconds a figure, so they do not drift apart
- `Cabezas Centro`, `Intensidad Ambiente` / `Intensidad Total` / `Intensidad
  Peak`, and the four
  energy levels with `Ciclo Energia` over them - the way down from the peak
  is `Nivel Fiesta Dinamico`, party movement with the dimmers taking turns
  between the running chase and the odd/even ping-pong (`Dimmer Programas`)
- `Luz Charla` and the four moments over the pieces above
- The beams' gobo wheel (20 positions), colour wheel (17) and prism, used the
  way a lit room uses them: gobos are texture in the haze from `Nivel Fiesta`
  up (parked open in the quiet levels), the shake bursts (`Gobo Shake`, the
  Pattern Jitter channel) are steps of the gobo wheel's own rotation, and the
  prism runs from `Nivel Fiesta` up - inserted spinning (every prism scene
  drives the rotation channel too) and parked out by `Prisma - None` in every
  level and moment that does not run its animation, so a prism never outlives
  the block that put it in. Since 2026-08-30 the wheel is used the way a
  professional room uses it rather than the way a generator can: the four
  heads are **dealt** different patterns (`Gobo Repartido 1-8`, one seat apart
  each, riding inside the gobo wheel's own rotation), every gobo scene states
  the **focus** channel that nothing had ever written - seventeen patterns
  projected at one end of its travel is most of what "se echaba en falta más
  variedad" was - and the prism dance ends on the other two things one
  rotation channel can do, `Prisma Giro Rapido` and `Prisma Giro Inverso`
- `Humo Auto`, and the three other rhythms beside it
- `Rueda Mezcla`, a collection over the per-group mix wheels, and `AUTO` over
  the colour wheel, the pixels' intensity, the panels' cycle, the haze, the
  energy cycle and the four floors

## Symmetry: one side runs backwards

With every head going the same way round a path, a circle sweeps the whole room
in parallel. The rig reads as designed when the pairs open and close together,
and the way to get that is to reverse the fixtures on one side of the centre
line - `x_rot` and pan invert are not involved, the EFX carries a `Direction`
per fixture. `house_right_fixture_ids` reads the sides off the plot's own
positions, so a re-hang changes the mirror by changing the plot; a fixture
parked off the rig has no side. Today that is MAC WASH #2 and BEAM 230W 7R #2
and #4 (fixtures 34, 21 and 23).

## Running on the music's beat

The show runs on the clock, and one dial re-times it. `Tempo Show` sits on
page 1: tap `M` to the music and the colour wheels, the mix wheels, the gobos,
the prism, the dimmer chases and the ping-pong all follow. The dial's time is one
tap, and each layer carries its own **multiplier** - how many taps it is worth
(`VCSpeedDial::applyFunctionsTime` computes `duration = time x multiplier`).
That multiplier is the whole trick: give every layer the same one and a single
tap makes the wheel, the prism and the dimmer exactly as long as each other,
which is what "se vuelven todos los programas locos" was (owner, 2026-08-29).
`qlctool check` refuses a flattened dial (`tap que aplana los programas`).

The head movement has a **second dial**, `Vel. Movimiento` on page 3, bound to
the same `M`: a key press reaches every widget bound to it
(`VCPage::handleKeyEvent` walks all matches), which is how the hand-built
console drove three dials from one key. It is separate because its numbers
are - a shape is sixteen taps where a colour is eight - and because it has to
re-time three things at once: the rotation, the EFX under it, **and the
crossfade**. QLC+ subtracts a chaser's fade from its EFX's own duration to get
the figure it draws (`EFX::loopDuration`), so a fade left at fixed
milliseconds stops the figure being a proportion of its step. Both dials also
sit on the SMC-PAD's encoders 2 and 3.

`Movimientos Suaves` is off the dial on purpose: its two slow chasers hold
one shape for a minute, which is not something anybody taps.

Two traps found on the show Mac's own QLC+ 5.2.2 the same night, both now
rules:

- **`ControlBPM` does not exist in 5.2.2.** A speed dial that drives the
  global BPM instead of its functions is a QLC+ 5.3 feature; 5.2.2 says
  "Unknown speed dial tag: ControlBPM" when it loads one and ignores it, so
  the tap does nothing. A tap key needs functions under it
  (`tap que no re-tempa nada`).
- **A chaser in Beats hands its fade to its steps as a raw number.** An EFX
  subtracts that from its own millisecond duration
  (`EFX::loopDuration() = duration() - overrideFadeInSpeed()`), so a movement
  chaser on Beats with a 10-beat crossfade turned a 16 s head sweep into a
  6 s one: "las cabezas van super rapido y no completan los giros". Beats is
  therefore only for chasers whose steps are Scenes
  (`unidades de tempo cruzadas`), and a Collection may not carry a `<Tempo>`
  at all - it has none, and QLC+ says so (`tempo en una coleccion`).

### When a newer QLC+ arrives

It has arrived: 5.3.0 on 2026-10-05 and 5.3.1 on 2026-11-05. The show still runs
on 5.2.2. On 2026-12-24 the official 5.3.1 build for macOS was run next to 5.2.2,
from a scratch folder, on copies of the workspaces with the inputs and outputs
removed:

- **The three workspaces load** with no error, as they do in 5.2.2.
- **`Vibra.qxw` plays the same.** Its eight room states were started over the web
  interface in both versions and all of them light. `Vibra-split.qxw` was played
  on 5.3.1 only, and all eight light there too. The still states send the same
  values on every channel in both versions when they are started in the same
  order. The moving ones step at random, so only their activity was compared, not
  their values.
- **`--bpm-tap` loads clean.** 5.3.1 knows `ControlBPM`; 5.2.2 still logs
  "Unknown speed dial tag". Two things to know before moving to it, both read in
  the 5.3.1 source and not tried: only a **tap** moves the global BPM
  (`VCSpeedDial::tap()`), and the web interface can send a time, a step or a
  factor but not a tap, so a tempo sent from a phone or tablet would not move the
  show.
- **The program inside the app has a new name.** `Contents/MacOS/qlcplus-qml` is
  now `Contents/MacOS/qlcplus5`. qlctool v0.2.7 looks for the old names, so with
  only 5.3.x installed `--validate` finds no QLC+, and `QLCTOOL_QLCPLUS` does not
  help: it takes any name not ending in `-qml` for QLC+ 4. Every command that
  names the executable, the Dock app's `--qlcplus` included, needs the new path.

Not checked: the rig itself, the SMC-PAD, DMX over USB, the tablet and the
audio-driven `--beats` build with a real input.

`qlctool newshow --bpm-tap` builds the show the way it *should* be built once
QLC+ supports `ControlBPM`: every music-following layer in **Beats** tempo
over an Internal generator, and page 1's tap driving the global BPM instead of
writing durations. Then no layer needs a multiplier at all - each states its
own beat count and one clock moves them together. It is a separate build
because 5.2.2 loads it and silently does nothing (the dial's tag is unknown to
it, and a tap would re-time neither the BPM nor any function). Movement stays
on the clock even there: a Beats chaser corrupts an EFX, whatever version is
reading it.

`qlctool newshow --beats` builds the audio-driven variant: the layers whose
steps are Scenes, plus the matrix cycles, go on QLC+'s **Beats** tempo with
the beat generator set to **Audio**, so a laptop left alone in a venue runs
its chases on the room's own music (`Vibra-beats.qxw`). An audio input has to
be picked in QLC+'s Configuration - the device is an application setting, not
part of the workspace, and with no input selected the beat never ticks. What
follows the music there is the gobos, the prism, the odd/even ping-pong and the
matrix cycles. The colour wheels do not: they change every few seconds on the
clock, as the heads do, and that show has no dial to re-time them. The
energy cycle stays on the clock everywhere: it measures the night rather than
the song, and a beat that never arrives must not be able to freeze it.

## The console

Built to a fixed **1440x900** - the show laptop's screen - so nothing scrolls
and nothing is off the edge. It is one multipage frame with four pages, and
the pages answer four different questions. `PgDn` and `PgUp` change page; the
arrows in the frame header do the same.

### Page 1 - Show

The only page the person who is *not* a lighting operator ever needs, and the
only one built with big buttons and sentences on them.

| Frame | What is in it |
| --- | --- |
| `LA SALA ESTÁ ASÍ` (solo) | `AUTO` at a quarter of the screen, the four moments, `BLANCO TOTAL` (work light) and `TODO NEGRO`. Exactly one runs at a time |
| `HUMO AMBIENTE` (solo) | how often the haze fires by itself: every 1 (`J`), 2, 4 or 8 minutes |
| `GOLPES` (plain) | `FLASH`, `FLASH LENTO`, `FLASH COLOR`, `HUMO YA`, `HUMO VERT`, `STROBO`, `STROBO SUAVE`. These add to whatever state is running |
| `SI ALGO VA MAL` | `PARAR TODO` - a `StopAll` button with a 1 s fade, driving no function of its own. `APAGON` - a `Blackout` action, and it latches: the first press forces every output to zero regardless of what is running underneath; the second press lifts it and gives that back. AUTO does nothing while the room is blacked out - it has to be pressed after the second `APAGON`, not instead of it |

Beside the frames sits the `Tempo Show` dial (`M`), described above.

Every button on this page that has a key carries it in its caption (`AUTO —
secuencia automática · Q`), and lines of plain Spanish between the frames say
what each part of the page is for. Nobody reads a key map at a venue.

**Each button also carries a glyph, and the caption starts with it** (`▶ AUTO`,
`⚡ FLASH`, `☁ HUMO YA`, `↔ AUTO normal`): "ni un solo icono en los botones"
(owner, 2026-09-22). QLC+'s own `<Icon>` is an absolute path into one machine's
disk, so a real icon would break on any other Mac; a glyph is part of the
caption and travels with the file. The glyph of a named button is in
`control_glyph.py`, the glyph of a whole family of picks in `pick_marks.py`, and
the tablet's map splits it back out into an `icon` field of its own so a tile
can draw it at tile size (`leading_glyph.py`).

**The solo frame is the fix, not a detail.** A solo frame stops every other
widget's function as soon as one starts, so putting `AUTO`, the moments, the
work light and the blackout in one makes "Ambiente and Fiesta at the same time"
unpressable. `ExcludeMonitored` is on, so a button only stops its function when
that button started it or when the function is the workspace's startup function
- which is what lets an autostarted `AUTO` still be taken over by a moment.

### Page 2 - JUGAR

The operator's family picker: use it to take one part of the look without
building a new state. Its reset strip has `AUTO`, the four moments, `BLANCO
TOTAL`, `TODO NEGRO`, `Flash 100%`, `Flash Color`, `Humo ON` and `Strobo
Rapido`. `Escape` and `Backspace` are global controls rather than duplicated
here; use `AUTO` twice if it is already green, or `Backspace` then `Q`, to
return completely.

| Frame | Hook first | Picks |
| --- | --- | --- |
| `GOLPES DE COLOR` (plain) | - | eighteen colours that show only while held |
| `COLOR` | `Colores completos`, `Colores simples`, `Pastel tenue`, `Multicolor`, `Rueda Mezcla`, `Luz Charla` | the palette's colours (white excepted) and both rainbows |
| `PIXELES` | `AUTO paneles`, `Paneles Charla` | twelve panel effects and `Paneles Manual` |
| `CABEZAS` | `AUTO lento`, `AUTO normal`, `AUTO rapido`, `Centro` | movement figures, fan, cross and stage aim |
| `GOBOS` | `AUTO gobos`, `Reposo` | gobos, dealt gobos and shakes in two inner pages |
| `PRISMA` | `AUTO prisma`, `Reposo` | all prism positions and rotations |

Every family from `COLOR` down is a `SoloFrame`: pressing a pick stops that
family's AUTO hook, and pressing its hook releases the pick and gives the
family back to the room state. The hooks are the state-owned interfaces, not
extra looks: `Luz Charla` is a Collection over its warm base and the beams'
white wheel position. `Paneles Charla` is the separate PIXELES hook: it sets
only the programmed panels' manual/off programme mode. Its intensity bases
(`Intensidad Total` and `Intensidad Charla Pixeles`) belong directly to
`Momento Charla`, outside the COLOR and PIXELES frames, so pressing a pick
cannot turn the talk look black. `Pixeles ON` leaves programme mode to `Ciclo
Paneles Mixto` on those panels, while continuing to park the mode of other
matrix-lit fixtures. A state change (`Q`, `F1`-`F4`) also brings its own family
choices back.

Pressing an active pick again stops it without restarting the hook, so that
family rests on its floor until its AUTO or a room state retakes it. Stopping the rig
colour-wheel hook aborts its 800 ms crossfade; the pick enters over the outgoing
scene's fade-out rather than as a hard cut.

A Toggle button monitors its function whoever started it and reports the start
to its SoloFrame (`VCButton::slotFunctionRunning` ->
`VCSoloFrame::slotFunctionStarting`), while the button's own stop clears every
source (`Function::stop`, `ManualVCWidget`), so a pick takes one family away
from a running Collection without stopping that Collection.
Duplicate Toggle buttons for one function both light (starter green, monitor
orange), and `Blackout` is the only button that must not be duplicated, which
is the basis of the `consola` rule change.

The color and pixel picks are one-member Collection wrappers, rather than the
state-owned leaf functions themselves: the SoloFrame can stop the wrapper
without a room state later starting that same pick again. They stay until their
family hook or a new room state releases them. Under AUTO, a head, gobo or
prism pick can be recovered by the energy cycle at its next step (up to eight
minutes); take a Moment first for a long manual look. `TODO NEGRO` is a normal
Toggle Scene, so its zero values remain HTP and do not use `ForceLTP`; use the
global `Backspace` panic control when an immediate stop of every running
function is required. Eight hooks have letters (`W` `C` `L` `R` `E` `A` `G`
`P`) and so do the two rainbows; the other picks, hooks and reset-strip
duplicates have no keyboard keys. The colour hits above the families are held
`Flash` buttons with `Override` and `ForceLTP`; they replace the running colour
only while pressed and never mix red over cyan into white.

### Page 3 - Control

For somebody who does know the rig: the direct controls that remain useful
beside JUGAR. The colour bank per fixture group is on keys 1-0 (with the colour
named on the button), alongside the XY pad, `Vel. Movimiento`, the dimmer
looks, fixture strobes, the `Master General` slider (the workspace's own
GrandMaster, scaling every output under whatever is already running),
`Humo Vertical`, held beam-colour picks, and the audio triggers with their
`Golpe Graves` button. The `Ráfagas del desk` frame is the tablet's: bursts of
smoke, strobe, flash and colour that stop by themselves after a few seconds, so
a lost connection cannot leave one on.

**The colour banks and held beam-colour picks are held, not latched**
(2026-09-02). Red, green and blue are Intensity channels and QLC+ mixes them
HTP, so a latched bank on top of a running state never showed its colour: AUTO
on cyan plus key `1` was *white* on twenty-seven fixtures. A Flash button with
**Override** puts its fader after every fader the state starts, and with
**ForceLTP** writes even RGB as LTP (`Scene::writeDMX`, `forceLTP=true` skips
the compare). Hold `1` and the heads are red - not red plus cyan - and release
it to restore the state's colour in the same frame.

### Page 4 - Librería

The material the show is built from, not buttons for a set: the two-colour
mixes, the matrix effects, the per-group wheels and matrix cycles, the
`MultiColor BEAM` looks (the beams' continuous half-colour channel - two
colours in one beam - per beam and per mirrored pair, the old console's "Multi
Color"), the panels' forty-two built-in effects, and beside those a `Vel.
Paneles` fader - a Level slider over the four panels' speed channel, the
hand-built console's "Strobo LED Effect Speed". The channel is in the Speed
group, so it is LTP, not HTP: the fader *monitors* the running value (the
cycle's 200) until somebody moves it, and from then on its Override fader wins
outright - at zero too, which is the slowest, not "the cycle's" - until the red
reset X hands the channel back (`VCSlider::writeDMXLevel`, 2026-09-02). `VEL.
AUTO` beside it moves that speed up and down by itself, and `Matriz en vivo` is
a live matrix widget. The two-colour mixes on this page are held with ForceLTP
like the banks, for the reason given on page 3. The two multipage frames inside
carry a label per page naming the group, because five pages of identically
captioned buttons is not a page count, it is a guess - and the page carries a
paragraph saying what it is for, because that many buttons otherwise read as
something somebody is supposed to be using.

Two rules shape all four pages:

- **A function and the functions it starts never share a solo frame** - except
  where that is the point, above. A Toggle button reports its function starting
  however it was started, so a master in the same solo frame as its own members
  dies the instant it starts them. Masters and chasers live in plain frames.
- **What does not fit goes on a page, not below the fold.**

## Keyboard

The night-running looks keep the letters the hand-built show had, so muscle
memory carries over. The moments are on `F1`-`F4`: a row of their own, and the
only keys that cannot collide with a colour bank on 1-0.

| Key | Function | Where |
| --- | --- | --- |
| `Q` | AUTO | page 1 |
| `F1` | Momento Charla | page 1 |
| `F2` | Momento Tranquilo | page 1 |
| `F3` | Momento Fiesta | page 1 |
| `F4` | Momento Locura | page 1 |
| `X` | Blanco Total | page 1 |
| `º` | Todo Negro | page 1 |
| `Space` | Flash 100% (held - white, shutters strobing fast) | page 1 |
| `-` | Flash 50% (held - same white, half the strobe speed) | page 1 |
| `.` | Flash Color (held - strobe over the running colour) | page 1 |
| `F` | Strobo Rapido (held - every shutter strobing, fast) | page 1 |
| `T` | Strobo Medio (held - the same, slow) | page 1 |
| `H` | Humo ON (held - the burst) | page 1 |
| `U` | Humo Vertical YA (held - the vertical smoke) | page 1 |
| `J` | Humo Auto (the haze timer, every minute) | page 1 |
| `M` | Tempo Show (tap the beat, every layer follows) | page 1 |
| `M` | Vel. Movimiento (the same taps, for the heads) | page 3 |
| `Backspace` | StopAll (`PARAR TODO`) | page 1 |
| `Escape` | Blackout (`APAGON` - it latches: press again to lift it) | page 1 |
| `W` | Rueda Colores (colour mode: completos) | page 2 |
| `C` | Rueda Simples (colour mode: simples) | page 2 |
| `L` | Rueda Pastel (colour mode: pastel tenue) | page 2 |
| `R` | Rueda Multicolor (colour mode: multicolor) | page 2 |
| `E` | Rueda Mezcla | page 2 |
| `A` | Movimientos Cabezas | page 2 |
| `G` | Gobo Animacion | page 2 |
| `P` | Prisma Animacion | page 2 |
| `'` | Jugar · Arcoiris Simultaneo (relative RGB rainbow) | page 2 |
| `¡` | Jugar · Arcoiris Pasos (the same, out of phase) | page 2 |
| `V` | Dimmer Chase (the sweep) | page 3 |
| `B` | Dimmer Chase 2 (the sweep, the other way) | page 3 |
| `Z` | Dimmer PingPong | page 3 |
| `K` | Dimmer Secuencia (rotation of the three) | page 3 |
| `S` | Strobo ON (shutter) | page 3 |
| `D` | Strobo OFF (shutter) | page 3 |
| `N` | Humo Vertical (only the panels' light for the smoke column: the smoke is `U`) | page 3 |
| `1`-`0` | held colour banks | page 3 |
| `PgDown` | next page | anywhere |
| `PgUp` | previous page | anywhere |

`tests/test_operator_manual.py` compares this table, and the pad grids below,
with the shipped console. `Vibra-beats.qxw` has the same keys except `M`: it
follows the music and has no dial to tap.

Keys 1-0 are on every colour bank: every widget sees every key press, so `1`
lights red on all five groups at once - for as long as it is
held (the banks are Flash buttons with ForceLTP, see page 3). As on the hand-built
console, `9` and `0` are not solids: they are the alternating `Azul / Rojo`
and `Rojo / Azul` looks (restored 2026-08-28; Naranja and Rosa stay in the
bank as keyless buttons). **Every widget sees
every key press on every page too**, visible or not - which is why the page-1
keys keep working while page 4 is on screen, and why every button's key is
unique, checked by a test.

## The SMC-PAD

The hardware surface. Universe 0 carries its MIDI input patch, on the
`M-VAVE SMC-PAD` profile, in omni ("1-16") mode. Omni is not optional: on a
fixed MIDI channel QLC+ stops folding the channel into the input number and
every pad addresses the wrong control.

**The USB cable may stay in.** The pad sends on every transport it has open
at once: with USB connected and its three `SINCO` ports enumerated, presses
still arrive over Bluetooth (measured on the device on 2026-08-29, see
[spectalive/smc-pad](https://github.com/spectalive/smc-pad)). An earlier
version of this page said the BLE side goes silent under USB; that was wrong.
The show lost on 2026-08-29 - "no pude usar el pad porque ni reseteándolo
reconocía las teclas" - was a port picked by its display name, below.
`swift midiports.swift` (in spectalive/smc-pad) prints every port under the
name QLC+ uses for it, next to the name macOS shows, which is the only way to
tell which line is which.

**Which port** is the machine's business, not the show's, and regenerating
leaves it alone. QLC+ names a MIDI port by its CoreMIDI `Model` property, which
is *not* the name macOS displays - so a port picked from a display name matches
nothing, QLC+ falls through to the saved line number, and the whole surface
goes dead. That happened on 2026-08-29, and it is why the generator now
preserves whatever port the file already names. Over Bluetooth the pad is
`ble device`, one port, unambiguous. Over USB it is three ports all named
`SINCO`, which QLC+ cannot tell apart by name - so on USB the saved line number
is doing the work and a re-pick in the Inputs/Outputs tab is the fix.

**If the pads do the wrong thing, reset the pad.** The show is bound to the
pad's *factory* map - MIDI channel 10, note 35 + pad number - so a factory reset
from MidiSuite puts the surface back exactly where the show expects it, with
nothing to configure afterwards. Verified 2026-08-29 by resetting and
re-measuring all four corners. That matters because `SHIFT` on this device is
not a modifier that sends MIDI: it edits settings that persist across a power
cycle. `SHIFT` + pads 1-8 changes preset, 13-14 transposes, 15-16 shifts the
octave - and a transposed or re-preset pad addresses controls the show has never
heard of, which looks exactly like a dead surface. The manual's full table is in
[`Manual/M-VAVE SMC-PAD - manual (transcripcion).md`](../Manual/M-VAVE%20SMC-PAD%20-%20manual%20(transcripcion).md).
Never press `SHIFT` on this pad to see what happens.

The pads are numbered as the panel prints them - PAD1 bottom-left, PAD13
top-left - and the layout is the owner's: the hits on the top two rows, the
room's states on the bottom two. The owner has also written it on the pads
themselves in marker (`Blan`, `Negro`, `Char`, `A`, `Fiest`, `Loc`, `Tran`,
`HV`, `H`, `ST`, `ST/SO`, `F`, `F/SO`, `F/C`, `C.B.A`), so the surface reads
correctly even with the LEDs dark. A photo of the panel is at
[`smc-pad-panel.jpg`](https://github.com/spectalive/smc-pad/blob/main/docs/smc-pad-panel.jpg), and it is also where to check what
`SHIFT` does, because the device prints that above every pad too. Changing this
table means changing what is written on the hardware.

| | | | |
| --- | --- | --- | --- |
| **13** Flash | **14** Flash lento | **15** Flash color | **16** *(libre)* |
| **9** Humo vert | **10** Humo ya | **11** Strobo | **12** Strobo suave |
| **5** AUTO | **6** Fiesta | **7** Locura | **8** Tranquilo |
| **1** Blanco total | **2** Todo negro | **3** Charla | **4** *(libre)* |

The first column is the punch, the second the gentler version of the same
thing. Pad 4 is free on purpose, and pad 16 since the beam wheel lost its button
(2026-09-22), so the `C.B.A` written on it no longer means anything. The panic
pair is deliberately **off** the pads: `PARAR TODO` is the pause button and
`APAGON` the record button, on the right edge, where a missed hit cannot reach
them. They are control changes, so they answer on either bank. The arrows `<`
and `>` page the console, and were measured not to move the pads' bank while
doing it. Knob 1 is the grand master, knob 2 the tempo dial, knob 3 the
movement dial.

**JUGAR lives on the second bank.** Press `PAD BANK` and the same top two rows
become the JUGAR hooks; the bottom two do nothing there:

| | | | |
| --- | --- | --- | --- |
| **13** Colores completos | **14** Mezcla | **15** AUTO normal | **16** AUTO gobos |
| **9** AUTO prisma | **10** Humo cada 1 min | **11** Arcoiris junto | **12** Arcoiris fases |
| **5** *(libre)* | **6** *(libre)* | **7** *(libre)* | **8** *(libre)* |
| **1** *(libre)* | **2** *(libre)* | **3** *(libre)* | **4** *(libre)* |

`AUTO normal` is the heads' movement cycle. The bank was written
against `SHIFT` until a capture on 2026-08-29 proved SHIFT sends no MIDI at
all: it selects the functions silkscreened on the pads themselves (SWING,
LATCH, SYNC), which never leave the device, so those eight buttons had never
once fired from the hardware.

**The trap: the pad remembers its bank, the show does not.** A pad left on bank
2 at the end of a night comes back on bank 2, and the top rows will fire the
JUGAR layer where the page expects the hits. If the pads do the wrong thing,
press `PAD BANK`. `qlctool check` refuses a console bound to a control the pad
cannot send, but nothing in the file can see which bank the hardware is on.

The pad's LEDs are lit by a small daemon, over Bluetooth, in the same colours as
the console buttons - dim while idle, full-bright while the function runs. It is
separate from QLC+ because the LEDs are not MIDI at all; it lives in
[spectalive/smc-pad](https://github.com/spectalive/smc-pad), whose
`docs/smc-pad-led.md` is the whole story. Its colours are this show's
`QLC+ Setups/Vibra.pads.json`, which `qlctool pad-palette` writes from
`Vibra.qxw` and `tests/test_pad_palette.py` pins. On a machine that runs the
show it is installed once, from a clone next to this one, and again whenever
that file changes:

```sh
../smc-pad/install-bridge.sh "$PWD/QLC+ Setups/Vibra.pads.json"
```

It starts at login, ahead of QLC+, which is the order it needs: the daemon
publishes a MIDI port and QLC+ binds to it when the workspace loads.

Two consequences worth knowing at a venue. If the daemon is restarted, the pads
stop updating until the workspace is reloaded - the show itself is unaffected,
because the pad's *input* is a different path. And if the pads sit at a flat
colour instead of the show's palette, the daemon is not running: the LEDs are
its doing entirely, and a factory-reset pad is uniformly magenta.

## Intensity and strobes

Colour is not the only thing that moves. Four dimmer looks - the running chase
in both directions (an EFX in Dimmer mode, the fixtures spread around the path
so the peak runs along the rig; `Dimmer Chase 2` reverses every fixture, the
hand-built console's key B), an odd/even ping-pong, and `Dimmer Secuencia`
(key K - M went back to being the tap key, as on the hand-built console):
the old console's rotation of the three, twenty seconds of steady
full light between ten-second programmes, restored verbatim from
DeluxeEventos2's chaser - and four strobes.

The strobes come in two kinds because the rig does. A fixture with a shutter
strobes itself, and `Strobo ON` / `Strobo OFF` drive it. A labelled strobe
range is driven inside that range - guessing *within* a labelled channel is
how a head goes dark mid-set: a MiN Wash puts "Closed" at 0-7. A channel with
no labels at all whose whole job is the strobe - the Vortex PARs' and the
panels' channel 5 - is driven as a bare speed, because the hand-built show ran
exactly those channels at 250/255 for years and leaving them out is how
`Strobo ON` shipped strobing half the rig (2026-08-27). `Strobo Rapido` (`F`)
and `Strobo Medio` (`T`) are the held version of the same thing: a Flash scene
driving every strobe-capable channel fast or at the slow flash's speed, colour
and dimmers left to the state. They used to be chasers flipping the rig
between a white scene and a black one, and that never worked on a lit room:
the black step wrote zeros to dimmers and RGB, all Intensity channels, and
Intensity is HTP - under any state holding the dimmers at 255 the zeros lost
and the "strobe" was white over the room's colour with never a black between,
while the beams' colour wheel was sent to white and back every 125 ms
(cross-audit, 2026-09-02). The LED bars have no strobe channel of any kind,
and nothing in QLC+ can blink them to black on top of a lit state, so they sit
the strobes out.

The three flashes are the third kind: **a held flash is the strobe** on this
show. `Flash 100%` is full white with every shutter driven near the top of
its range, `Flash 50%` the same white at half the strobe speed - that is what
"50%" meant on the hand-built console - and `Flash Color` (`.`) raises every
dimmer and strobes every shutter *without writing a colour*, so the rig
strobes in whatever the running state has it wearing. The one flash that must
never strobe is `Golpe Graves`, the plain white twin the audio triggers'
bass bar presses: a strobe fired by whatever the PA does is a strobe nobody
chose, and `estrobo en manos del audio` checks it stays that way.

None of these is in `AUTO`. They are for somebody standing at the laptop: a
strobe running unattended all night is not a decision to make by default.

## Audio triggers

Five spectrum bands, one of them bound: the bass presses `Golpe Graves`, the
plain white flash on page 3 beside the triggers widget. A Flash button is the
right target for a bar, not the wrong one - a bar calls `pressFunction` on
the way up and `releaseFunction` on the way down, exactly how a Flash button
expects to be worked, so it lets go on its own the moment the level drops
rather than latching on for the rest of the night. It is its own scene rather
than one of the GOLPES for two reasons that both bit already: `Blanco Total`
sits in the room-state solo frame, so binding it there had the music killing
`AUTO` on every kick, and `Flash 100%` now strobes - a strobe fired by
whatever the PA does is a strobe nobody chose (`estrobo en manos del audio`).

The other four bands ship deliberately unbound - not a setting left for
somebody at the venue, an empty pairing the generator ships on purpose, so no
strobe or chase can be triggered by the room's own music with nobody
deciding when. Binding one is a decision to make at the venue with the real
music playing: the threshold and the target both need tuning by ear, and it
needs an audio input picked in QLC+'s Configuration first.

## Starting it without anyone there

QLC+ can do the last step itself: set a **startup function** (the green flag in
the Function Manager) to `AUTO`, and turn on **Project autostart** under
Configuration → System. Then powering the laptop on brings the show up with no
clicks. Command line does the kiosk half of that job too:
`qlcplus -k -f -o "QLC+ Setups/Vibra-split.qxw"` opens straight to the Virtual
Console (`-k`), fullscreen (`-f`), with the workspace loaded (`-o`) - no
clicks needed at the laptop. There is no `-p` to add to that on this build:
it was a v4-only operate flag, absent from the installed 5.2.2's option list
(confirmed against the real binary, see
[qlc5-verification.md](https://github.com/spectalive/qlctool/blob/v0.2.7/docs/qlc5-verification.md)), and `-k` alone is what gets to
the console.

**Kiosk mode has no on-screen exit.** `App::createKioskCloseButton()` is an
empty stub in this build, so nothing on the screen closes the window; `Cmd+Q`
still does.

## The console on a phone

`-w` turns on QLC+'s own web server, on port 9999 unless `--wp <port>`
overrides it - `-w`/`--wp` confirmed on the installed 5.2.2, the default port
number read from the same engine source that grounds the rest of this repo's
QLC+5 claims (`webaccessbase.cpp`, `DEFAULT_PORT_NUMBER`). Add it to the launch
line: `qlcplus -k -f -w -o "QLC+ Setups/Vibra-split.qxw"`. Then, phone and Mac
on the same network, `http://<mac-ip>:9999` in a browser gets a touch copy of
the Virtual Console - useful for confirming a look while standing at the rig
instead of at the laptop, which is what most of the "confirm on site" tasks in
the backlog (`todo/`) are waiting on. The web build declares Button, Frame and
SpeedDial support (also Slider, XYPad, CueList, Clock, AudioTriggers), so page
1's frames and buttons, JUGAR's buttons, and page 3's two speed dials all come
through - the phone shows what the laptop shows, not a cut-down page.
