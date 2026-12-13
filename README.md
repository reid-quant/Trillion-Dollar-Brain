# The Simulated Hours

The code behind each simulation video on the channel. Videos are grouped by YouTube playlist, and every video gets its own folder inside its playlist's folder, with the model, its data, its results and a README on how to run it and how much to trust it.

## Money Psychology

Folder: [`money-psychology/`](money-psychology/)

| # | Folder | Video | What it simulates |
|---|---|---|---|
| 01 | [`money-psychology/ep01-quietly-get-rich/`](money-psychology/ep01-quietly-get-rich/) | *Psychology of People Who Quietly Get Rich* | A high-earning visible spender against a median-income quiet builder over 30 years, same markets and luck, played out 20,000 times. Odds, not a forecast and not financial advice. |
| 02 | [`money-psychology/ep02-salary-happiness/`](money-psychology/ep02-salary-happiness/) | *The Exact Salary Where Money Stops Making You Happier* | 20,000 careers lived twice, once spending every raise and once banking half of it, with a daily happiness score built from four studies, to find where more pay stops helping. Odds, not a forecast and not financial advice. |
| 03 | [`money-psychology/ep03-loyal-employees/`](money-psychology/ep03-loyal-employees/) | *Why Loyal Employees Quietly Lose $350,000* | A worker who never leaves their first employer against one who switches every few years until 40, pay and savings from 25 to 65, played out 20,000 times. Odds, not a forecast and not financial advice. |
| 04 | [`money-psychology/ep04-pricing-tricks/`](money-psychology/ep04-pricing-tricks/) | *7 Psychological Pricing Tricks Quietly Draining You* | What seven everyday pricing tricks cost 20,000 shoppers over 30 years once the extra spending is counted as money not invested, and what three checkout rules win back. Odds, not a forecast and not financial advice. |
| 05 | [`money-psychology/ep05-dream-house/`](money-psychology/ep05-dream-house/) | *Why Buying Your "Dream House" Makes You Less Happy* | One household buying a bigger house 45 minutes out or a smaller one 15 minutes away, money, commute time and debt over 30 years, lived 20,000 times. Odds, not a forecast and not financial advice. |
| 06 | [`money-psychology/ep06-quitting-job/`](money-psychology/ep06-quitting-job/) | *The Real Math of Quitting Your Job to Start a Business* | One business idea played two ways, quitting on day one or building on the side with a kill switch at month 18, savings and survival over five years, for 20,000 founders. Odds, not a forecast and not financial advice. |
| 07 | [`money-psychology/ep07-trading-crypto/`](money-psychology/ep07-trading-crypto/) | *Why Your Brain Is Wired to Lose at Trading and Crypto* | An index buyer, an active trader and a 90/10 "fun money" firewall on the same market path, $25,000 plus $400 a month for ten years, played out 20,000 times. Odds, not a forecast and not financial advice. |
| 08 | [`money-psychology/ep08-bad-investments/`](money-psychology/ep08-bad-investments/) | *Why People Refuse to Walk Away From Bad Investments* | A $50,000 position that has just gone bad: hold it for ten years waiting to get back to even, or cut it with a rule written on day one, over 20,000 paths. Odds, not a forecast and not financial advice. |
| 09 | [`money-psychology/ep09-debt-strategy/`](money-psychology/ep09-debt-strategy/) | *Why the "Wrong" Debt Strategy Actually Works Better* | Avalanche against snowball on $24,000 across four debts: the exact interest, then 20,000 borrowers per plan with a guessed chance of giving up. Odds, not a forecast and not financial advice. |
| 10 | [`money-psychology/ep10-couples-money/`](money-psychology/ep10-couples-money/) | *The Money Habit That Breaks Most Couples* | A saver married to a spender on $130,000 a year, with uncoordinated separate accounts or a "yours, mine and ours" system, net worth and card-debt years over 20 years, lived 20,000 times. Odds, not a forecast and not financial advice. |
| 11 | [`money-psychology/ep11-net-worth-brain/`](money-psychology/ep11-net-worth-brain/) | *What Happens to Your Brain at Every Net Worth Level* | Four starting net worths, $10,000 to $1,000,000, each lived 20,000 times for ten years with the same markets and surprise bills, to see when a bill stops being a threat and when growth starts paying for life. Odds, not a forecast and not financial advice. |
| 12 | [`money-psychology/ep12-generations/`](money-psychology/ep12-generations/) | *The Money Psychology of Every Generation* | One identical saver dropped into four eras, saving 12% of income toward a 20% down payment at that generation's home-price-to-income ratio, 20,000 times each. Odds, not a forecast and not financial advice. |
| 13 | [`money-psychology/ep13-cars/`](money-psychology/ep13-cars/) | *Why Smart People Buy Cars They Can't Afford* | A new $55,000 car every six years on a loan against a used $22,000 car every ten, with the difference invested, over 20,000 thirty-year careers. Odds, not a forecast and not financial advice. |
| 14 | [`money-psychology/ep14-old-new-money/`](money-psychology/ep14-old-new-money/) | *The Psychology of Old Money vs. New Money* | The same $5,000,000 run two ways for 60 years, fixed big spending with high fees and concentrated bets against a 3.5% flexible draw with low fees and diversification, 20,000 times. Odds, not a forecast and not financial advice. |
| 15 | [`money-psychology/ep15-friendships/`](money-psychology/ep15-friendships/) | *What Happens to Your Friendships When You Get Richer* | What $550 a month of keeping up with a richer friend group would have become over 20 years if invested, across 20,000 market paths. Odds, not a forecast and not financial advice. |
| 16 | [`money-psychology/ep16-everyone-richer/`](money-psychology/ep16-everyone-richer/) | *Why Everyone Seems Richer Than You (Psychology Explains)* | 20,000 households with random incomes and a random taste for visible spending, to see how often the flashiest fifth sits below the median net worth after 15 years. Odds, not a forecast and not financial advice. |
| 17 | [`money-psychology/ep17-smart-not-rich/`](money-psychology/ep17-smart-not-rich/) | *Why Smart People Often Aren't Rich (Psychology Explains)* | Two savers putting away $12,000 a year for 25 years, one who researches for five years and keeps stepping out of the market, one who is always invested, 20,000 times. Odds, not a forecast and not financial advice. |
| 18 | [`money-psychology/ep18-first-100k/`](money-psychology/ep18-first-100k/) | *Why Your First $100,000 Changes Your Brain* | $1,000 a month invested for up to 40 years, 20,000 times, with the median time to $100,000, $200,000, $300,000 and $1,000,000. Odds, not a forecast and not financial advice. |

## Run it

You need Python 3. Each episode folder runs the same way:

```
cd money-psychology/ep01-quietly-get-rich
pip install -r requirements.txt && python sim.py
```

Add `v` (`python sim.py v`) to print every stress test from Money Psychology episode 07 (trading and crypto).

Episodes 01 to 10 also include `slides.py`, which redraws the video's data slides from the same run: `python slides.py sim.py slides`.

Random seeds are fixed, so you get the same numbers as the video.

These are simple models with labelled guesses. They show how a situation behaves; they are not forecasts and they are not financial advice. Change the guesses at the top of each script and see what you get.
