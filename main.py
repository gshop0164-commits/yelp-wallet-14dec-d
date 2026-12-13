"""Three stars, because the wallet is stitched to this customer for life."""

import os

TEXT = (
    "★★★☆☆ Affectionate service, chaotic checkout: he apologizes while "
    "buying a $64 smart water bottle, then bills me for Duolingo unopened "
    "since 'hola.' I'd leave, but I'm stitched to the problem."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(TEXT)


if __name__ == "__main__":
    emit()
