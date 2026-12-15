import pathlib

root = pathlib.Path.cwd()
out = pathlib.Path(__file__).parent
cfg = (
    (root / "campaigns/release-clifft.toml")
    .read_text()
    .replace('classification = "official"', 'classification = "smoke"')
    .replace('"../', f'"{root}/')
)
header, *variants = cfg.split("[[variants]]")
for order in ("forward", "reverse"):
    contents = header.replace(
        'profile_id = "release-clifft"', 'profile_id = "draper-' + order + '"'
    )
    (out / (order + ".toml")).write_text(
        contents
        + "".join("[[variants]]" + v for v in (variants if order == "forward" else variants[::-1]))
    )
