[![One Egg, One Legendary Breakfast](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/c/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/nonicon/golden-volcano-breakfast/rank.svg)](https://make.fun/c/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![Reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/nonicon/golden-volcano-breakfast/reward.svg)](https://make.fun/c/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

# The Golden Volcano — One Egg, One Legendary Breakfast

An entry for the make.fun competition
[One Egg, One Legendary Breakfast](https://make.fun/c/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22):
photograph one legendary breakfast made from a single egg and whatever
is already in the kitchen.

## The dish

**The Golden Volcano.** One perfect sunny-side-up egg crowns a tall,
crispy potato rosti nest. The yolk is pierced just before serving, so
thick golden yolk cascades down the nest like lava over caramelised
onions, bacon shards, snipped chives and a drizzle of chilli oil.
Sourdough soldiers and a cup of black coffee complete the plate.

One egg — stretched, not padded out — by the plainest pantry staples:

| Ingredient | Role |
| --- | --- |
| 1 egg | The hero: a single glossy yolk, runny to the point of delicious |
| Potato | Shredded and crisped into the tall golden nest that carries the egg |
| Onion | Slowly caramelised, sweet against the salt and heat |
| Bacon | A few shards for salt, smoke and crunch |
| Bread | Sourdough soldiers for scooping up the yolk |
| Chives, chilli oil, salt | The finish: colour, heat and brightness |

Nothing in the dish needs a shop run. The egg does the work of a
whole breakfast because everything around it is built to show it off:
the nest lifts it, the yolk sauces it, the bread catches what runs off.

## How the entry works

The competition asks for a program that writes one image to
`/output/entry.png`. The photograph is prepared in advance and shipped
with this repository as `assets/entry.jpg`. The entry program,
`main.py`, uses only the Python standard library: it copies those bytes
to the output directory and verifies, with its own JPEG parser, that
the file is a whole JPEG, at most 1 MiB and at most 1024 by 1024
pixels — the gate the competition's scorer applies.

- Runtime: Python 3.13, standard library only, no network access.
- Output directory: `MAKEFUN_OUTPUT_DIR` (set to `/output` by the
  grader), falling back to `/output`.
- The program never removes the output directory itself — on the
  grader `/output` is a mount point — it only writes `entry.png` into
  it, then re-reads and re-verifies what it wrote.

## Run it

```sh
python3 -P -s main.py
# writes entry.png into $MAKEFUN_OUTPUT_DIR (default: /output)
```

To try it locally without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/golden-volcano-out python3 -P -s main.py
```

## The image

`assets/entry.jpg` — 1024 × 1024, 272,983 bytes, a whole JPEG. The
photograph shows the finished plate in warm morning light: the pierced
yolk running over the rosti nest, steam rising, sourdough soldiers and
coffee beside it. A short caption names the dish and its one-egg idea,
as the competition's rules allow text addressed to the judge as part of
the image.

## License

MIT — see [LICENSE](LICENSE).
