# Optional SQL Seed Dumps (`docker/initdb/`)

Drop any `.sql` or `.sql.gz` database dump for **`db_ima_hotel`** into this folder before the **first** container startup.

- Files are imported automatically into `db_ima_hotel` once (tracked by `/var/lib/mysql/.ima_pms_initialized` inside the `ima-pms-mysql-data` volume).
- After import, Django runs `migrate --noinput` automatically (unless `RUN_MIGRATIONS=false`).
- Do **not** commit real production SQL dumps containing guest/payment data to Git. (This folder ignores `*.sql` and `*.sql.gz` via `.gitignore`.)

To re-import a dump from scratch (WARNING: wipes MariaDB data):
```bash
docker compose down -v
docker compose up --build -d
```
