from pathlib import Path
from jinja2 import Environment, FileSystemLoader, StrictUndefined
import yaml

from validate import validate_site


def main() -> None:
    base_dir = Path(__file__).parent
    data_path = base_dir / "data" / "sites.yaml"
    out_dir = base_dir / "out"
    out_dir.mkdir(exist_ok=True)

    with data_path.open("r", encoding="utf-8") as fh:
        payload = yaml.safe_load(fh) or {}

    sites = payload.get("sites", [])
    if not sites:
        raise ValueError("No 'sites' found in data/sites.yaml")

    all_errors: list[str] = []
    for site in sites:
        all_errors.extend(validate_site(site))

    if all_errors:
        print("Validation failed:")
        for err in all_errors:
            print(f"  - {err}")
        raise SystemExit(1)

    env = Environment(
        loader=FileSystemLoader(base_dir / "templates"),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("dualstack_ce.j2")

    for site in sites:
        rendered = template.render(site=site)
        out_file = out_dir / f"{site['name']}.cfg"
        out_file.write_text(rendered, encoding="utf-8")
        print(f"Rendered: {out_file}")


if __name__ == "__main__":
    main()
