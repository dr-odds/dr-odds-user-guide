"""Regenerate the two website-chat Markdown files from the player guides."""

from pathlib import Path
import posixpath
import re


ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/dr-odds/dr-odds-user-guide/blob/main"
MEDIA = "https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main"
TOPICS = (
    "start-here", "account-security", "player", "shop-wallet-data", "data", "games",
    "backgammon", "backgammon-rules", "tournaments", "tournament-formats",
    "poker", "roulette", "slot-machine",
    "game-communication", "help",
)
MANAGEMENT_SECTIONS = {
    ("en", "tournaments"): "Create and manage an event if authorized",
    ("fa", "tournaments"): "ساخت و مدیریت رویداد با مجوز",
    ("en", "slot-machine"): "Owner settings, if you manage the feature",
    ("fa", "slot-machine"): "تنظیمات صاحب کلاب",
}
INTRO = {
    "en": """# Dr.odds player help

This guide covers account access, clubs, games, wallets, shop, match history and support
for players using the website or mobile app. Check the selected account, club,
membership, enabled features and current screen before following a procedure.
Images show examples. Use the written instructions alongside the numbered callouts.

The site assistant can explain documented screens and steps. Check live amounts,
account status, payments, transfers and results in the app or with private support.
""",
    "fa": """# راهنمای بازیکن Dr.odds

این راهنما دسترسی حساب، عضویت کلاب، بازی، کیف پول، خرید، سابقه و پشتیبانی
در سایت و اپ Dr.odds را پوشش می‌دهد. هنگام دنبال‌کردن مراحل، حساب و کلاب
فعال، وضعیت عضویت، قابلیت‌های فعال و متن صفحه را بررسی کنید.
تصاویر نمونه‌اند و توضیح شماره‌های روی آن‌ها در متن آمده است.

دستیار سایت می‌تواند صفحه‌ها و مراحل را توضیح دهد. برای بررسی موجودی، وضعیت
حساب، تراکنش یا نتیجهٔ فعلی، صفحهٔ برنامه یا پشتیبانی خصوصی را ببینید.
""",
}
LINK = re.compile(r"(!?\[[^\]\n]*\]\()([^)\s]+)(\))")
HEADING = re.compile(r"^(#{1,5}) ", re.MULTILINE)


def source_text(locale: str, topic: str) -> str:
    source = ROOT / locale / f"{topic}.md"
    content = source.read_text(encoding="utf-8").strip()
    management = MANAGEMENT_SECTIONS.get((locale, topic))
    if management:
        heading = re.compile(rf"^## {re.escape(management)}\n", re.MULTILINE)
        start = heading.search(content)
        if not start:
            raise ValueError(f"Review the player/management boundary in {source.name}")
        end = re.search(r"^## ", content[start.end():], re.MULTILINE)
        retained = content[start.end() + end.start():] if end else ""
        if topic == "slot-machine":
            # The final player questions follow the owner section without a heading.
            questions = re.search(r"^\*\*[^\n]*[؟?]\*\*", content[start.end():], re.MULTILINE)
            if questions:
                retained = ("## " + ("Common questions" if locale == "en" else "سؤال‌های پرتکرار")
                            + "\n\n" + content[start.end() + questions.start():])
        content = content[:start.start()].rstrip() + "\n\n" + retained

    def replace_link(match: re.Match[str]) -> str:
        prefix, target, suffix = match.groups()
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE):
            return match.group()
        target_path, anchor_sep, anchor = target.partition("#")
        full_target = posixpath.normpath(f"{locale}/{target_path}") if target_path else f"{locale}/{topic}.md"
        host = MEDIA if full_target.startswith("media/") else REPOSITORY
        return f"{prefix}{host}/{full_target}{anchor_sep}{anchor}{suffix}"

    expanded = HEADING.sub(r"\1# ", LINK.sub(replace_link, content))
    title, _, body = expanded.strip().partition("\n")
    source_label = "Full guide and images" if locale == "en" else "راهنمای کامل و تصاویر"
    return f"{title}\n\n[{source_label}]({REPOSITORY}/{locale}/{topic}.md)\n{body}"


def main() -> None:
    destination = ROOT / "knowledge"
    destination.mkdir(exist_ok=True)
    for locale in ("en", "fa"):
        sections = [source_text(locale, topic).strip() for topic in TOPICS]
        document = INTRO[locale].strip() + "\n\n" + "\n\n".join(sections) + "\n"
        (destination / f"player-{locale}.md").write_text(document, encoding="utf-8")


if __name__ == "__main__":
    main()
