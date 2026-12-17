# Group-Chat Reply

[![make.fun badge](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/biruttt/makefun-groupchat-reply/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/biruttt/makefun-groupchat-reply/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

A tiny Python program built for the make.fun bounty
[The One Reply That Ends Any Group Chat](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26).

## The idea

Every heated group chat runs on the same fuel: nobody wants to be the
person who stops typing first. So instead of taking a side, the reply
changes the stakes. It declares, with fake-official calm, that the next
person to send a message has to host. Suddenly the last word is not a
trophy anymore — it is a chore with a guest list. The argument does not
get won; it gets adjourned, because continuing it now costs somebody a
living room, snacks, and a cleanup.

## What it does

Running the script writes the one-line ruling to the output file, with
no trailing newline and nothing extra around it. The destination is
chosen in this order:

1. `$OUTPUT_PATH`, when that environment variable is set.
2. `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`, when that is set.
3. `/output/entry.txt` as the final fallback.

Parent directories are created when they do not exist yet, so the
script also works in a fresh output folder.

## Running it

```bash
python3 main.py
```

To try it locally without touching the default output location, point
it somewhere temporary:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

Only the Python standard library is used, so there is nothing to
install before running it.
