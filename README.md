# 🐹 Sneeze Rocket

A hamster that flies by **sneezing**! Tap to ACHOO your way through the kitchen.

A free HTML5 game for kids aged 5–10. The whole game is **one `index.html` file**:

- no libraries or game engine
- no images or sound files (everything is drawn and played by code)
- no ads, no tracking and no data collection
- works offline on phones, tablets and computers

**▶ Play online:** https://ommwagh.github.io/sneeze-rocket/

<p align="center"><img src="screenshots/title.png" width="260" alt="Sneeze Rocket title screen"> <img src="screenshots/play.png" width="260" alt="Sneeze Rocket play screen"></p>

## How to play
Every tap makes the hamster sneeze, which blasts it upwards. Fly through the gaps between the cupboards and the jar stacks. How far can you get?

- 🧀 **Cheese**: +1 point
- 🧂 **Pepper**: MEGA SNEEZE, smash straight through cupboards for a few seconds
- 🪶 **Feather**: TICKLE TURBO, non-stop sneezes fly you through automatically

**Controls:** Tap the screen, click, or press `Space` / `↑` / `W`. Press `M` to mute.

Your best score and your mute setting are saved on your own device.

## Run it yourself
Download this repo and double-click `index.html`. That's it. You don't need a server or to install anything.

## Put it on itch.io
1. On itch.io, choose **Upload new project**. Set **Kind of project** to `HTML` and **Pricing** to `No payments`.
2. Zip **just the `index.html` file** (not the folder), upload the ZIP, and tick **"This file will be played in the browser"**.
3. Embed options: set the viewport to **400 × 700**, tick **Mobile friendly** (Portrait), and tick **Fullscreen button**.
4. Use `screenshots/cover.png` (630 × 500) as the cover image, and add the other screenshots.

Store page text you can paste in:
- **Short description:** A hamster that flies by sneezing! Tap to ACHOO through the kitchen.
- **Genre:** Action
- **Tags:** one-button, casual, kids, family-friendly, cute, funny, endless, mobile, hamster
- **Description:**

> Achoo! Help a brave little hamster fly through a busy kitchen. Every tap is a sneeze that blasts it upwards. Weave between the cupboards and jars, grab cheese for points, and look out for power-ups:
> - Pepper: MEGA SNEEZE, smash right through cupboards!
> - Feather: TICKLE TURBO, non-stop sneezes fly you through automatically
>
> Controls: tap, click or press Space.
> Made for kids aged 5-10. Free, with no ads and no tracking.

## Tests
Automated play-tests run in a real browser (Chromium with Playwright). **13 checks pass with zero console errors.** In these tests, a bot flew for 26 seconds and scored 39, collected both power-ups, crashed when it stopped sneezing, restarted, kept the best score after a reload, and worked with phone taps and the mute button.

```bash
pip install playwright
python -m playwright install chromium
python tests/test_game.py
```

## Licence
[MIT](LICENSE) © 2026 Om Wagh
