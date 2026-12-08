from pathlib import Path

HOOK_AND_CAPTIONS = (
    'AI SHORTS FORMULA. HOOK (0-2s): open on the alarm at 06:00 and the wallet '
    'balance that moved overnight, with the line "My AI farmed a testnet while I '
    'slept" and the open loop: how much did it make? CAPTIONS: word-by-word, '
    'bold white with yellow on numbers, bottom third, every dollar figure '
    'highlighted.'
)

RETENTION_AND_TOOLS = (
    'RETENTION: beat map — 02:00 the agent swaps tokens, 03:30 it dodges a rug, '
    '05:00 it almost sells the farm; a re-hook every 6 seconds ("then it did '
    'something stupid"); final beat: the balance now and the question tomorrow '
    'answers. TOOLS: Midjourney for frames, ElevenLabs for voice, CapCut '
    'auto-captions, 9:16, 30fps. Rerun daily with the same locks.'
)

ENTRY = " ".join((HOOK_AND_CAPTIONS, RETENTION_AND_TOOLS))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
