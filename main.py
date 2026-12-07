#!/usr/bin/env python3
"""Write one perfect Indonesian dish recipe to /output/entry.txt.

Deterministic and standard-library only: the same text is written
on every run, with no input, network access, or randomness.
The recipe is a single dish from first line to last: beef rendang.
"""

from pathlib import Path

ENTRY = """Rendang Daging Sapi - West Sumatran beef rendang, for 4
Dark, glossy beef in coconut curry cooked until the oil splits and spices cling to every piece: intensely aromatic, tender, and deeply savoury.

Ingredients: 600g beef chuck, 4cm chunks; 400ml coconut milk; 200ml water; 6 shallots, 4 garlic cloves, 5 red chillies, 3cm ginger, 3cm galangal, 3cm turmeric, blended smooth; 2 lemongrass stalks, bruised; 4 kaffir lime leaves; 2 turmeric leaves (or bay leaves); 1 tsp ground coriander; 50g toasted coconut (kerisik); 1.5 tsp salt; 1 tsp palm sugar.

Steps:
1. Simmer beef, paste, lemongrass, leaves, coriander, coconut milk and water over medium heat, uncovered, 10 minutes until fragrant.
2. Lower to low; simmer 90 minutes, stirring every 15 minutes, until beef is tender and sauce thickens.
3. Stir in kerisik, salt and sugar; cook 30-40 minutes on low, stirring often, until sauce is dark brown, almost dry and oil glistens.
4. Rest 10 minutes. Serve with hot rice."""


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
