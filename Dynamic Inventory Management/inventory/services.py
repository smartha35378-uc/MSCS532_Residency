"""inventory.services

Django-facing service layer that holds the in-memory Treap and loads the initial dataset.

IMPORTANT: The dataset CSV is treated as READ-ONLY.
- We only *read* the CSV at startup.
- We never write back to it, so it remains unedited.
"""

from __future__ import annotations
from dataclasses import asdict
from typing import Dict, List, Optional
import csv

from django.conf import settings

from .treap_ds import InventoryTreap, InventoryItem


# A single, module-level Treap instance (PoC: in-memory store).
# In production, you'd likely persist to a DB and/or build caching around it.
TREAP = InventoryTreap(seed=42)


def load_dataset_once() -> None:
    """Load the initial inventory dataset from the CSV file into TREAP.

    Safe to call multiple times; it will re-upsert the same records.
    """
    csv_path = settings.INVENTORY_DATASET_CSV

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            item = InventoryItem(
                sku=row["sku"].strip(),
                name=row["name"].strip(),
                quantity=int(row["quantity"]),
                price=float(row["price"]),
            )
            TREAP.insert(item)


def item_to_dict(item: InventoryItem) -> Dict:
    """Convert InventoryItem to JSON-serializable dict."""
    return asdict(item)


def inorder_items() -> List[Dict]:
    return [item_to_dict(x) for x in TREAP.inorder()]


def get_item(sku: str) -> Optional[Dict]:
    item = TREAP.search(sku)
    return item_to_dict(item) if item else None


def add_or_replace_item(sku: str, name: str, quantity: int, price: float) -> Dict:
    item = InventoryItem(sku=sku, name=name, quantity=quantity, price=price)
    TREAP.insert(item)
    return item_to_dict(item)


def change_qty(sku: str, delta: int) -> Dict:
    item = TREAP.update_quantity(sku, delta)
    return item_to_dict(item)


def delete_item(sku: str) -> bool:
    return TREAP.delete(sku)


def range_items(low: str, high: str) -> List[Dict]:
    return [item_to_dict(x) for x in TREAP.range_query(low, high)]
