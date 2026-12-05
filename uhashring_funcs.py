"""مولّد تلقائياً — مكتبة uhashring لـ APL.

مكتبة uhashring للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uhashring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UHASHRING_FUNCS = {
    "وهاشرينج_رينج_كيتاما_كيتاما_رينج": "uhashring.ring_ketama.KetamaRing",
    "وهاشرينج_رينج_كيتاما_كيتاما_رينج_هاشي": "uhashring.ring_ketama.KetamaRing.hashi",
    "وهاشرينج_رينج_ميتا_ميتا_رينج": "uhashring.ring_meta.MetaRing",
    "وهاشرينج_رينج_ميتا_ميتا_رينج_هاشي": "uhashring.ring_meta.MetaRing.hashi",
    "وهاشرينج_رينج_هاش_رينج": "uhashring.ring.HashRing",
    "وهاشرينج_رينج_هاش_رينج_أضف_نود": "uhashring.ring.HashRing.add_node",
    "وهاشرينج_رينج_هاش_رينج_احذف_نود": "uhashring.ring.HashRing.remove_node",
    "وهاشرينج_رينج_هاش_رينج_برينت_كونتينوم": "uhashring.ring.HashRing.print_continuum",
    "وهاشرينج_رينج_هاش_رينج_جلب": "uhashring.ring.HashRing.get",
    "وهاشرينج_رينج_هاش_رينج_جلب_بوينتس": "uhashring.ring.HashRing.get_points",
    "وهاشرينج_رينج_هاش_رينج_جلب_سيرفير": "uhashring.ring.HashRing.get_server",
    "وهاشرينج_رينج_هاش_رينج_جلب_مفتاح": "uhashring.ring.HashRing.get_key",
    "وهاشرينج_رينج_هاش_رينج_جلب_نود": "uhashring.ring.HashRing.get_node",
    "وهاشرينج_رينج_هاش_رينج_جلب_نود_بورت": "uhashring.ring.HashRing.get_node_port",
    "وهاشرينج_رينج_هاش_رينج_جلب_نود_بوس": "uhashring.ring.HashRing.get_node_pos",
    "وهاشرينج_رينج_هاش_رينج_جلب_نود_هوستنام": "uhashring.ring.HashRing.get_node_hostname",
    "وهاشرينج_رينج_هاش_رينج_جلب_نود_ويغت": "uhashring.ring.HashRing.get_node_weight",
    "وهاشرينج_رينج_هاش_رينج_جلب_نود_ينستانك": "uhashring.ring.HashRing.get_node_instance",
    "وهاشرينج_رينج_هاش_رينج_جلب_نوديس": "uhashring.ring.HashRing.get_nodes",
    "وهاشرينج_رينج_هاش_رينج_جلب_ينستانسيس": "uhashring.ring.HashRing.get_instances",
    "وهاشرينج_رينج_هاش_رينج_ريجينيرات": "uhashring.ring.HashRing.regenerate",
    "وهاشرينج_رينج_هاش_رينج_كرر_نوديس": "uhashring.ring.HashRing.iterate_nodes",
    "وهاشرينج_رينج_هاش_رينج_مدى": "uhashring.ring.HashRing.range",
    "وهاشرينج_مونكي_باتش_ميمكاتش": "uhashring.monkey.patch_memcache",
}

UHASHRING_CONSTS = {
}

IMPORT_MODULES = ['uhashring', 'uhashring.monkey', 'uhashring.ring', 'uhashring.ring_ketama', 'uhashring.ring_meta']
IMPORT_CHECK = r"(?<![\w.])(?:uhashring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UHASHRING_HELP = [
    "# uhashring - مكتبة uhashring للغة APL",
]

_UHASHRING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uhashring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UHASHRING_CONSTS:
        return UHASHRING_CONSTS[word]
    if word in UHASHRING_FUNCS:
        return UHASHRING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UHASHRING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UHASHRING_TOKEN.sub(_uhashring_replace, text)
