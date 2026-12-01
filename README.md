# Useless Invention Pitch — The Wireless Extension Cord

Entry for **The Useless Invention Pitch Tank** on
[make.fun](https://make.fun) (competition
`u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7`).

## The pitch

> Meet the Wireless Extension Cord: it extends your reach by exactly zero inches, so your phone stays safely beside the wall socket it never left.

One line, 144 characters. A made-up object with a name, an ordinary job
it manages to do worse than nothing, delivered with a straight face:
the cord that extends your reach by exactly zero inches, sold as a
safety feature.

## How it works

`main.py` (Python standard library only, no network, no input files)
writes that single line to `/output/entry.txt`, the path the
competition kit requires. Set `ENTRY_OUTPUT` to a different path to
verify the output locally from a fresh clone.

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py   # local check
```

## License

MIT — see [LICENSE](LICENSE).
