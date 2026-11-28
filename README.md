# Doppio poster — AI note taker in 60+ languages

[![make.fun](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/a5044673838-gif/doppio-poster/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/a5044673838-gif/doppio-poster/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

An original poster for Doppio, the AI note taker for meetings, classes and
calls, made for the make.fun bounty "Make a Doppio poster, post it on X,
win $2".

![Doppio poster](doppio-poster.png)

The poster is a dark-plum "meeting at night" design with a coral sound-wave
ribbon flowing across it. Its hook is the language switch: "Bangla, then
English — mid-sentence. Doppio keeps up." Under it, three facts from the
brief: it transcribes 60+ languages even when speakers switch mid-sentence,
no bot joins the meeting, and audio is never stored — it is transcribed live,
then gone. It closes with "Summary + action items right after the meeting"
and "Try free: heydoppio.com" (free, 2 hours a month, no card needed). The
official Doppio logo is shown unaltered at the top, in its dark-background
colours.

The poster is posted on X from @ibx1112599 with the caption the competition
requires. Places go by the post's likes, reposts and quotes at the deadline.

## The poster

`doppio-poster.png` (1080x1350) is rendered entirely in code by
`make_poster.py` (Python + PIL, no image generator): a plum gradient
background, sound-wave lines, the official Doppio logo drawn exactly per its
SVG geometry, and Outfit 700/500/400 text (`Outfit-Bold.ttf`,
`Outfit-Medium.ttf`, `Outfit-Regular.ttf`, static instances of the Outfit
variable font from Google Fonts). Re-render it with:

    python3 make_poster.py

## The post

`POST.json` holds the post's address:

    {"url": "https://x.com/<handle>/status/<id>"}

## Run it

`main.ts` (Node 22) copies `POST.json` from the repository to the output
directory, where the house reads it. That is all the program has to do.

    mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

`out/POST.json` is then byte for byte this directory's `POST.json`.
