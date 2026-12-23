import csv
import os
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any


def init_csv(file_path: Path, fieldnames: list[str]) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    if not file_path.exists() or file_path.stat().st_size == 0:
        with file_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()


def append_row(
    file_path: Path, fieldnames: list[str], row: dict[str, Any]
) -> None:
    init_csv(file_path, fieldnames)
    filtered_row = {col: row.get(col, "") for col in fieldnames}
    with file_path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writerow(filtered_row)


def iter_rows(file_path: Path) -> Iterator[dict[str, str]]:
    if not file_path.exists():
        return
    with file_path.open("r", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def find_rows(
    file_path: Path,
    predicate: Callable[[dict[str, str]], bool],
    limit: int | None = None,
) -> list[dict[str, str]]:
    result: list[dict[str, str]] = []
    for row in iter_rows(file_path):
        if predicate(row):
            result.append(row)
            if limit is not None and len(result) >= limit:
                break
    return result


def _temp_path_for(file_path: Path) -> Path:
    return file_path.with_name(f"{file_path.name}.tmp")


def update_rows(
    file_path: Path,
    fieldnames: list[str],
    predicate: Callable[[dict[str, str]], bool],
    updater: Callable[[dict[str, str]], dict[str, Any]],
) -> int:
    if not file_path.exists():
        return 0

    tmp_path = _temp_path_for(file_path)
    updated_count = 0

    try:
        with (
            file_path.open("r", encoding="utf-8", newline="") as src,
            tmp_path.open("w", encoding="utf-8", newline="") as dst,
        ):
            reader = csv.DictReader(src)
            writer = csv.DictWriter(dst, fieldnames=fieldnames)
            writer.writeheader()

            for row in reader:
                if predicate(row):
                    new_row = updater(dict(row))
                    writer.writerow(
                        {col: new_row.get(col, "") for col in fieldnames}
                    )
                    updated_count += 1
                else:
                    writer.writerow(
                        {col: row.get(col, "") for col in fieldnames}
                    )

        if updated_count > 0:
            os.replace(tmp_path, file_path)
        else:
            tmp_path.unlink(missing_ok=True)

        return updated_count
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


def delete_rows(
    file_path: Path,
    fieldnames: list[str],
    predicate: Callable[[dict[str, str]], bool],
) -> int:
    if not file_path.exists():
        return 0

    tmp_path = _temp_path_for(file_path)
    deleted_count = 0

    try:
        with (
            file_path.open("r", encoding="utf-8", newline="") as src,
            tmp_path.open("w", encoding="utf-8", newline="") as dst,
        ):
            reader = csv.DictReader(src)
            writer = csv.DictWriter(dst, fieldnames=fieldnames)
            writer.writeheader()

            for row in reader:
                if predicate(row):
                    deleted_count += 1
                else:
                    writer.writerow(
                        {col: row.get(col, "") for col in fieldnames}
                    )

        if deleted_count > 0:
            os.replace(tmp_path, file_path)
        else:
            tmp_path.unlink(missing_ok=True)

        return deleted_count
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


def write_rows() -> None:
    return None
