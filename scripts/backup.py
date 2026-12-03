
import subprocess
from pathlib import Path


def create_backup():
    # Find the project directory
    project_dir = Path(__file__).resolve().parents[1]

    # Iceberg warehouse location
    warehouse_path = project_dir / "warehouse"

    if not warehouse_path.exists():
        raise FileNotFoundError("Iceberg warehouse not found!")

    print("Starting Kopia backup...")

    # Create Kopia snapshot
    subprocess.run(
        ["kopia", "snapshot", "create", str(warehouse_path)],
        check=True
    )

    print("Kopia backup completed successfully!")


if __name__ == "__main__":
    create_backup()
