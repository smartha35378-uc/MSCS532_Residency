# Django Inventory Treap PoC (UI + CLI)

This is a **Phase 2 Proof-of-Concept** Django project that demonstrates a **Treap** data structure
used for dynamic inventory management.

## Dataset (Read-Only)
The initial inventory is loaded from: `data/inventory_dataset.csv`

**Important:** The application treats this CSV as **read-only**:
- It is only read at startup (`services.load_dataset_once()`).
- The app never writes back to the CSV file.

## Run the Web UI
```bash
pip install django
cd django_inventory_poc
python manage.py runserver
```

Web UI pages:
- `http://127.0.0.1:8000/` (Home)
- `http://127.0.0.1:8000/ui/items/` (Items list + search)
- `http://127.0.0.1:8000/ui/items/add/` (Add / Upsert)
- `http://127.0.0.1:8000/ui/items/range/` (Range query)

JSON API base:
- `http://127.0.0.1:8000/api/`

## Run the CLI (management command)
```bash
python manage.py inventory_cli
```

Type `help` to see available commands.

## Unit tests (data structure)
```bash
python -m unittest inventory.test_treap_ds
```
