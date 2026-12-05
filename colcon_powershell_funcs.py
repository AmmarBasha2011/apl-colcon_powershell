"""مولّد تلقائياً — مكتبة colcon_powershell لـ APL.

مكتبة colcon_powershell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colcon_powershell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLCON_POWERSHELL_FUNCS = {
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون": "colcon_powershell.shell.powershell.PowerShellExtension",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_إنشاء_باكاج_سكريبت": "colcon_powershell.shell.powershell.PowerShellExtension.create_package_script",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_إنشاء_بريفيكس_سكريبت": "colcon_powershell.shell.powershell.PowerShellExtension.create_prefix_script",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_إنشاء_هوك_ألحق_قيمة": "colcon_powershell.shell.powershell.PowerShellExtension.create_hook_append_value",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_إنشاء_هوك_بريبيند_قيمة": "colcon_powershell.shell.powershell.PowerShellExtension.create_hook_prepend_value",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_جلب_ملف_يكستينسيونس": "colcon_powershell.shell.powershell.PowerShellExtension.get_file_extensions",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_جينيرات_كوماند_ينفيرونمينت": "colcon_powershell.shell.powershell.PowerShellExtension.generate_command_environment",
    "كولكون_بويرشيل_شيل_بويرشيل_وهيتش_يكسيكوتابل": "colcon_powershell.shell.powershell.which_executable",
}

COLCON_POWERSHELL_CONSTS = {
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_بريوريتي": "colcon_powershell.shell.powershell.PowerShellExtension.PRIORITY",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_فورمات_STR_SET_ENV_VAR": "colcon_powershell.shell.powershell.PowerShellExtension.FORMAT_STR_SET_ENV_VAR",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_فورمات_STR_USE_ENV_VAR": "colcon_powershell.shell.powershell.PowerShellExtension.FORMAT_STR_USE_ENV_VAR",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_فورمات_STR_كومينت_LINE": "colcon_powershell.shell.powershell.PowerShellExtension.FORMAT_STR_COMMENT_LINE",
    "كولكون_بويرشيل_شيل_بويرشيل_بوير_شيل_يكستينسيون_فورمات_STR_ينفوك_سكريبت": "colcon_powershell.shell.powershell.PowerShellExtension.FORMAT_STR_INVOKE_SCRIPT",
}

IMPORT_MODULES = ['colcon_powershell', 'colcon_powershell.shell.powershell']
IMPORT_CHECK = r"(?<![\w.])(?:colcon_powershell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLCON_POWERSHELL_HELP = [
    "# colcon_powershell - مكتبة colcon_powershell للغة APL",
]

_COLCON_POWERSHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colcon_powershell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLCON_POWERSHELL_CONSTS:
        return COLCON_POWERSHELL_CONSTS[word]
    if word in COLCON_POWERSHELL_FUNCS:
        return COLCON_POWERSHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLCON_POWERSHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLCON_POWERSHELL_TOKEN.sub(_colcon_powershell_replace, text)
