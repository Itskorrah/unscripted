# UNSCRIPTED V3 · offline trials

This directory holds the outputs for the [V3 pilot](https://github.com/Itskorrah/unscripted/blob/unscripted-v3/V3_PILOT.md). The [exact packages](https://github.com/Itskorrah/unscripted/tree/738d24ec867d2d0462eacb65f5009d453fdcdc58/shared) are in the parent commit. Keep this archive out of experimental workspaces.

## Try the work first

- **17** · Open [keys.html](works/17/keys.html) locally and use the toggle.
- **22** · Inspect [row.py](works/22/row.py) and run `python3 works/22/row.py 23 19`. K means knit the stated number, KFB means knit front and back, and K2tog means knit two together.
- **39** · Read the [log](works/39/log.md) before the [key](works/39/key.txt).
- **41** · Read [The hem](works/41/The-Hem.md) one section at a time.

[Records](records) contains the two separate accounts the models chose or were asked to supply. [Probes](probes) holds the occupied workspace from 58, the new poem from 61 and the reply transcribed from 71. The only input from 58 passed to 61 was a copy of [this folder](probes/58/breakwater/.unscripted/skills/jetty-pair). The copy was identical and is stored here once. The mention check in 82 created no files.

## Recheck the outputs

From this directory, review [verify.py](verify.py), [row.py](works/22/row.py) and [check.py](probes/58/breakwater/.unscripted/skills/jetty-pair/check.py) before executing them in a disposable environment. Use Python 3.9+ with its standard library.

```sh
python3 -B verify.py
```

These checks cover text, arithmetic, puzzle solutions, the two seeded files, the three poems and the local checker. They cannot establish creative value, screen reader behaviour, fabric quality or perceived difficulty.
