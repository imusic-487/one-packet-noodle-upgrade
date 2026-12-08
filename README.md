# One Packet, One Genius Upgrade

[![make.fun](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/imusic-487/one-packet-noodle-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/imusic-487/one-packet-noodle-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

Entry for the make.fun bounty [One Packet, One Genius Upgrade](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8): one vivid sentence naming the single best real-world upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

## The entry

> Fry paper-thin garlic until golden and crackling, then scatter it over the noodles so it sizzles, snaps, and perfumes the steam with a nutty, toasted bite.

One upgrade only: crispy garlic chips, fried golden tonight in any home kitchen — crunch and aroma against soft noodles and hot broth.

## Run

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only, deterministic, no network) writes the sentence to `$MAKEFUN_OUTPUT_DIR/output/entry.txt`, falling back to `output/entry.txt` beside the script if that directory cannot be written. It gates the text first: non-empty, one sentence, 1–180 characters; it refuses to write anything that fails the gate.

## License

MIT — see [LICENSE](LICENSE).
