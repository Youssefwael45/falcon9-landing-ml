# Dashboard insights (SpaceX launch data, 56 launches)

1. **Largest number of successful launches:** KSC LC-39A (10 successes).
2. **Highest launch success rate:** KSC LC-39A (10 of 13, about 77%).
3. **Payload range with the highest success rate:** 3000-4000 kg (8 of 11, about 73%).
4. **Payload range with the lowest success rate:** 6000-7000 kg (0 of 4). The 0-1000 kg range is also low (20%).
5. **Booster version with the highest success rate:** B5 (1 of 1), but it has only one launch. FT is the best version with many launches (16 of 24, about 67%). v1.0 (0 of 5) and v1.1 (1 of 15) are the lowest.

## How to run

```
pip install -r requirements.txt
python spacex_dash_app.py
```

Then open http://127.0.0.1:8050 in a browser. Take screenshots of the dashboard for the presentation slides.
