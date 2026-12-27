"""Three dots, one minute of hope, zero message."""

import os


class VanishingDots:
    """What flashes through your head while the chat goes quiet."""

    thought = (
        "Those dots typed for a minute then vanished, just like me "
        "staring at my laundry pile before pretending I never saw it."
    )

    def send(self) -> None:
        assert 0 < len(self.thought) <= 140, "dots vanish fast; keep it short"
        print(self.thought)
        if os.path.isdir("/output"):
            try:
                with open("/output/entry.txt", "w", encoding="utf-8") as f:
                    f.write(self.thought + "\n")
            except OSError:
                pass


if __name__ == "__main__":
    VanishingDots().send()
