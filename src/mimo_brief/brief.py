from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BriefInput:
    title: str
    items: tuple[str, ...]
    audience: str = "项目负责人"
    tone: str = "简洁、专业、偏行动导向"

    def validate(self) -> None:
        if not self.title.strip():
            raise ValueError("title cannot be empty")
        if not self.items:
            raise ValueError("at least one item is required")
        if any(not item.strip() for item in self.items):
            raise ValueError("items cannot contain empty text")


def build_messages(brief: BriefInput) -> list[dict[str, str]]:
    brief.validate()
    item_text = "\n".join(f"{index}. {item}" for index, item in enumerate(brief.items, start=1))

    return [
        {
            "role": "system",
            "content": (
                "你是一个擅长整理项目进展的中文 AI 助手。"
                "请把用户提供的零散记录改写成可直接发送的简报，"
                "避免夸大事实，不编造未提供的信息。"
            ),
        },
        {
            "role": "user",
            "content": (
                f"标题：{brief.title}\n"
                f"读者：{brief.audience}\n"
                f"语气：{brief.tone}\n\n"
                "原始记录：\n"
                f"{item_text}\n\n"
                "请输出以下结构：\n"
                "1. 今日摘要：3 句话以内\n"
                "2. 关键进展：项目符号列表\n"
                "3. 下一步行动：项目符号列表\n"
                "4. 风险或待确认：如没有就写“暂无”"
            ),
        },
    ]


def render_dry_run(messages: list[dict[str, str]]) -> str:
    blocks = []
    for message in messages:
        blocks.append(f"[{message['role']}]\n{message['content']}")
    return "\n\n---\n\n".join(blocks)

