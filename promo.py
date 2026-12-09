import os
import json
from sources import DONATION_LINKS, PROMO_CONFIG

# Все варианты текстов и подзаголовков для карточки поддержки экипажа
# (приложение само выберет случайный вариант при показе в ленте и в Настройках)
DONATION_TEMPLATES = [
    {
        "id": "promo_crew_fuel_1",
        "badge": "ПОДДЕРЖКА БОРТА",
        "title": "Бортовой журнал • Бройлер-747",
        "subtitle": "Чаевые экипажу на авиационное топливо",
        "content": (
            "Уважаемые пассажиры! Топливо в баках «Бройлера-747» на исходе, "
            "а впереди ещё целый эшелон отборного юмора.\n\n"
            "Если наш борт поднял вам настроение — угостите экипаж чашечкой кофе!"
        ),
        "images": [],
    },
    {
        "id": "promo_crew_tips_2",
        "badge": "ПОДДЕРЖКА БОРТА",
        "title": "Говорит командир корабля",
        "subtitle": "Добровольная благодарность команде борта",
        "content": (
            "Наш полёт проходит в штатном режиме на высоте 10 000 мемов без всплывающей рекламы на весь экран.\n\n"
            "Поддержать работу бортовых систем и выход свежих рейсов можно добровольными чаевыми экипажу."
        ),
        "images": [],
    },
    {
        "id": "promo_crew_dutyfree_3",
        "badge": "ПОДДЕРЖКА БОРТА",
        "title": "Бортовой Duty Free • Бройлер-747",
        "subtitle": "Поддержать выход свежих рейсов",
        "content": (
            "Стюардессы уже разнесли свежие мемы по салону! "
            "Если хотите поблагодарить команду за мягкую посадку и отборный юмор — выберите удобный способ ниже."
        ),
        "images": [],
    },
]

# Партнёрские карточки (свои картинки и собственные кнопки ссылок)
PARTNER_ITEMS = [
    # {
    #     "id": "partner_1",
    #     "badge": "ПАРТНЁР БОРТА",
    #     "title": "Заголовок партнёра",
    #     "content": "Текст предложения",
    #     "images": ["https://..."],
    #     "buttons": [{"id": "btn_1", "title": "Перейти", "url": "https://..."}],
    #     "enabled": False,
    # }
]


def get_active_buttons() -> list[dict]:
    return [
        {
            "id": item["id"],
            "title": item["title"],
            "url": item["url"],
        }
        for item in DONATION_LINKS
        if item.get("enabled", True) and item.get("url")
    ]


def export_promo_json(out_dir: str, now_iso: str) -> None:
    promo_path = os.path.join(out_dir, "promo.json")
    enabled = bool(PROMO_CONFIG.get("enabled", True))
    buttons = get_active_buttons()

    donation_templates = []
    if enabled and buttons:
        for tpl in DONATION_TEMPLATES:
            donation_templates.append(
                {
                    "id": tpl["id"],
                    "badge": tpl.get("badge", "ПОДДЕРЖКА БОРТА"),
                    "title": tpl["title"],
                    "subtitle": tpl.get("subtitle", ""),
                    "content": tpl["content"],
                    "images": tpl.get("images", []),
                }
            )

    partner_items = []
    if enabled:
        for p in PARTNER_ITEMS:
            if p.get("enabled", True):
                partner_items.append(
                    {
                        "id": p["id"],
                        "badge": p.get("badge", "ПАРТНЁР БОРТА"),
                        "title": p.get("title", "Партнёр борта"),
                        "content": p.get("content", ""),
                        "images": p.get("images", []),
                        "buttons": p.get("buttons", []),
                    }
                )

    payload = {
        "updated_at": now_iso,
        "enabled": enabled,
        "first_position": int(PROMO_CONFIG.get("first_position", 7)),
        "repeat_every": int(PROMO_CONFIG.get("repeat_every", 25)),
        "donation_links": buttons,
        "donation_templates": donation_templates,
        "partner_items": partner_items,
    }

    with open(promo_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(
        f"[Promo] Сохранено в promo.json: шаблонов={len(donation_templates)}, "
        f"партнёров={len(partner_items)}, кнопок={len(buttons)}."
    )
