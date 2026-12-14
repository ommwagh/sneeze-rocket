import asyncio
from playwright.async_api import async_playwright
from harness import Run, open_game, shot, g, canvas_point

BOT = '''() => {
  window.__maxMega = 0; window.__maxTickle = 0; window.__cheese = 0;
  window.__bot = setInterval(() => {
    const G = window.__game; if (G.state !== 'play') return;
    window.__maxMega = Math.max(window.__maxMega, G.mega); window.__maxTickle = Math.max(window.__maxTickle, G.tickle);
    const h = G.ham; let target = 330;
    for (const o of G.obs) if (!o.broken && o.x + o.w > h.x - h.r - 4) { target = (o.top + o.bot) / 2 + 12; break; }
    const pu = G.items.find(it => it.kind !== 'cheese' && it.x > h.x - 10 && it.x < h.x + 120);
    if (pu) target = pu.y + 28;   // go for power-ups like a player would
    if (h.y > target && h.vy > -40) window.dispatchEvent(new KeyboardEvent('keydown', {code: 'Space'}));
  }, 16);
}'''

async def main():
    run = Run('Sneeze Rocket')
    async with async_playwright() as p:
        browser, page = await open_game(p, '', run=run)
        run.check('starts on ready screen', await g(page, 'G.state') == 'ready')
        await shot(page, 'sneeze_1_title')

        await page.keyboard.press('Space')
        await page.wait_for_timeout(100)
        run.check('Space starts the game', await g(page, 'G.state') == 'play')
        await page.evaluate(BOT)
        await page.wait_for_timeout(9000)
        await shot(page, 'sneeze_2_midgame')
        await page.wait_for_timeout(17000)
        st = await g(page, '({state: G.state, score: G.score, spawned: G.spawned})')
        run.check('bot survives 26s of play (game is passable)', st['state'] == 'play', st)
        run.check('score goes up when passing cupboards/cheese', st['score'] >= 15, st['score'])
        mm = await page.evaluate('[window.__maxMega, window.__maxTickle]')
        run.check('pepper power-up (MEGA SNEEZE) collected and active', mm[0] > 3, mm[0])
        run.check('feather power-up (TICKLE TURBO) collected and active', mm[1] > 3.5, mm[1])

        await page.evaluate('clearInterval(window.__bot)')
        await page.wait_for_timeout(4500)
        st = await g(page, '({state: G.state, best: G.best, score: G.score})')
        run.check('without sneezing the hamster crashes -> game over', st['state'] == 'over', st)
        saved = await page.evaluate("localStorage.getItem('sneeze_best')")
        run.check('best score saved to localStorage', saved is not None and int(saved) == st['best'], saved)
        await shot(page, 'sneeze_3_gameover')
        await page.keyboard.press('Space')
        await page.wait_for_timeout(150)
        run.check('tap after game over returns to ready screen', await g(page, 'G.state') == 'ready')
        await page.reload(); await page.wait_for_timeout(300)
        run.check('best score survives a page reload', await g(page, 'G.best') == st['best'])
        await browser.close()

        # ---- phone with touch ----
        browser, page = await open_game(p, '', mobile=True, run=run)
        size = await page.evaluate("(() => { const r = document.getElementById('c').getBoundingClientRect(); return [r.width, r.height, r.left, r.top]; })()")
        run.check('canvas fits the phone screen', size[0] <= 390 and size[1] <= 844 and size[0] > 350, size)
        x, y = await canvas_point(page, 200, 400)
        await page.touchscreen.tap(x, y)
        await page.wait_for_timeout(100)
        st = await g(page, '({state: G.state, vy: G.ham.vy})')
        run.check('touch tap starts game and sneezes', st['state'] == 'play' and st['vy'] < 0, st)
        mx, my = await canvas_point(page, 364, 28)
        before = await page.evaluate("localStorage.getItem('sneeze_muted')")
        await page.touchscreen.tap(mx, my)
        after = await page.evaluate("localStorage.getItem('sneeze_muted')")
        run.check('mute button toggles sound', after == 'true' and before != after, (before, after))
        await page.wait_for_timeout(300)
        await shot(page, 'sneeze_4_phone')
        await browser.close()
    ok = run.summary()
    print('ALL GOOD' if ok else 'NEEDS FIXES')

asyncio.run(main())
