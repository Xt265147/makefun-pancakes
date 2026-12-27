"""Pancakes: tall, tender, golden, one line."""

from pathlib import Path

line = "Whisk 200g flour, 2 tsp baking powder, salt, 300ml milk, 1 egg, just lumpy; rest 10 min, fry in butter on medium-low till bubbles pop, flip once \u2014 trick: sparkling water last."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
