import os

TEXT = "My resolution to meditate daily died when my mind became a grocery list and I fell asleep sitting up."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    content = ''.join([TEXT, chr(10)])
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Invalid content")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
    print(f"{path} {len(content)}")


if __name__ == "__main__":
    main()
