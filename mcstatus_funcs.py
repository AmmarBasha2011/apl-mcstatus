"""مولّد تلقائياً — مكتبة mcstatus لـ APL.

مكتبة mcstatus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcstatus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCSTATUS_FUNCS = {
    "مكستاتوس_ريسبونسيس_أساس_أساس_ستاتوس_بليرس": "mcstatus.responses.base.BaseStatusPlayers",
    "مكستاتوس_ريسبونسيس_أساس_أساس_ستاتوس_ريسبونس": "mcstatus.responses.base.BaseStatusResponse",
    "مكستاتوس_ريسبونسيس_أساس_أساس_ستاتوس_ريسبونس_اس_قاموس": "mcstatus.responses.base.BaseStatusResponse.as_dict",
    "مكستاتوس_ريسبونسيس_أساس_أساس_ستاتوس_ريسبونس_بويلد": "mcstatus.responses.base.BaseStatusResponse.build",
    "مكستاتوس_ريسبونسيس_أساس_أساس_ستاتوس_فيرسيون": "mcstatus.responses.base.BaseStatusVersion",
    "مكستاتوس_ريسبونسيس_بيدروك_بيدروك_ستاتوس_بليرس": "mcstatus.responses.bedrock.BedrockStatusPlayers",
    "مكستاتوس_ريسبونسيس_بيدروك_بيدروك_ستاتوس_ريسبونس": "mcstatus.responses.bedrock.BedrockStatusResponse",
    "مكستاتوس_ريسبونسيس_بيدروك_بيدروك_ستاتوس_ريسبونس_بويلد": "mcstatus.responses.bedrock.BedrockStatusResponse.build",
    "مكستاتوس_ريسبونسيس_بيدروك_بيدروك_ستاتوس_فيرسيون": "mcstatus.responses.bedrock.BedrockStatusVersion",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_بلير": "mcstatus.responses.java.JavaStatusPlayer",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_بلير_بويلد": "mcstatus.responses.java.JavaStatusPlayer.build",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_بليرس": "mcstatus.responses.java.JavaStatusPlayers",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_بليرس_بويلد": "mcstatus.responses.java.JavaStatusPlayers.build",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_ريسبونس": "mcstatus.responses.java.JavaStatusResponse",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_ريسبونس_بويلد": "mcstatus.responses.java.JavaStatusResponse.build",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_فيرسيون": "mcstatus.responses.java.JavaStatusVersion",
    "مكستاتوس_ريسبونسيس_جافا_جافا_ستاتوس_فيرسيون_بويلد": "mcstatus.responses.java.JavaStatusVersion.build",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات": "mcstatus.responses.forge.ForgeData",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات_بويلد": "mcstatus.responses.forge.ForgeData.build",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات_تشانيل": "mcstatus.responses.forge.ForgeDataChannel",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات_تشانيل_بويلد": "mcstatus.responses.forge.ForgeDataChannel.build",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات_تشانيل_ديكود": "mcstatus.responses.forge.ForgeDataChannel.decode",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات_مود": "mcstatus.responses.forge.ForgeDataMod",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات_مود_بويلد": "mcstatus.responses.forge.ForgeDataMod.build",
    "مكستاتوس_ريسبونسيس_فورج_فورج_بيانات_مود_ديكود": "mcstatus.responses.forge.ForgeDataMod.decode",
    "مكستاتوس_ريسبونسيس_كويري_كويري_بليرس": "mcstatus.responses.query.QueryPlayers",
    "مكستاتوس_ريسبونسيس_كويري_كويري_بليرس_بويلد": "mcstatus.responses.query.QueryPlayers.build",
    "مكستاتوس_ريسبونسيس_كويري_كويري_ريسبونس": "mcstatus.responses.query.QueryResponse",
    "مكستاتوس_ريسبونسيس_كويري_كويري_ريسبونس_اس_قاموس": "mcstatus.responses.query.QueryResponse.as_dict",
    "مكستاتوس_ريسبونسيس_كويري_كويري_ريسبونس_بويلد": "mcstatus.responses.query.QueryResponse.build",
    "مكستاتوس_ريسبونسيس_كويري_كويري_سوفتوار": "mcstatus.responses.query.QuerySoftware",
    "مكستاتوس_ريسبونسيس_كويري_كويري_سوفتوار_بويلد": "mcstatus.responses.query.QuerySoftware.build",
    "مكستاتوس_ريسبونسيس_ليجاسي_ليجاسي_ستاتوس_بليرس": "mcstatus.responses.legacy.LegacyStatusPlayers",
    "مكستاتوس_ريسبونسيس_ليجاسي_ليجاسي_ستاتوس_ريسبونس": "mcstatus.responses.legacy.LegacyStatusResponse",
    "مكستاتوس_ريسبونسيس_ليجاسي_ليجاسي_ستاتوس_ريسبونس_بويلد": "mcstatus.responses.legacy.LegacyStatusResponse.build",
    "مكستاتوس_ريسبونسيس_ليجاسي_ليجاسي_ستاتوس_فيرسيون": "mcstatus.responses.legacy.LegacyStatusVersion",
    "مكستاتوس_سيرفير_MC_سيرفير": "mcstatus.server.MCServer",
    "مكستاتوس_سيرفير_MC_سيرفير_لوكوب": "mcstatus.server.MCServer.lookup",
    "مكستاتوس_سيرفير_أساس_جافا_سيرفير": "mcstatus.server.BaseJavaServer",
    "مكستاتوس_سيرفير_أساس_جافا_سيرفير_اسينك_لوكوب": "mcstatus.server.BaseJavaServer.async_lookup",
    "مكستاتوس_سيرفير_أساس_جافا_سيرفير_لوكوب": "mcstatus.server.BaseJavaServer.lookup",
    "مكستاتوس_سيرفير_بيدروك_ترانسبورت": "mcstatus.server.BedrockTransport",
    "مكستاتوس_سيرفير_بيدروك_سيرفير": "mcstatus.server.BedrockServer",
    "مكستاتوس_سيرفير_بيدروك_سيرفير_اسينك_ستاتوس": "mcstatus.server.BedrockServer.async_status",
    "مكستاتوس_سيرفير_بيدروك_سيرفير_ستاتوس": "mcstatus.server.BedrockServer.status",
    "مكستاتوس_سيرفير_بيدروك_سيرفير_لوكوب": "mcstatus.server.BedrockServer.lookup",
    "مكستاتوس_سيرفير_جافا_سيرفير": "mcstatus.server.JavaServer",
    "مكستاتوس_سيرفير_جافا_سيرفير_اسينك_بينج": "mcstatus.server.JavaServer.async_ping",
    "مكستاتوس_سيرفير_جافا_سيرفير_اسينك_ستاتوس": "mcstatus.server.JavaServer.async_status",
    "مكستاتوس_سيرفير_جافا_سيرفير_اسينك_كويري": "mcstatus.server.JavaServer.async_query",
    "مكستاتوس_سيرفير_جافا_سيرفير_بينج": "mcstatus.server.JavaServer.ping",
    "مكستاتوس_سيرفير_جافا_سيرفير_ستاتوس": "mcstatus.server.JavaServer.status",
    "مكستاتوس_سيرفير_جافا_سيرفير_كويري": "mcstatus.server.JavaServer.query",
    "مكستاتوس_سيرفير_ليجاسي_سيرفير": "mcstatus.server.LegacyServer",
    "مكستاتوس_سيرفير_ليجاسي_سيرفير_اسينك_ستاتوس": "mcstatus.server.LegacyServer.async_status",
    "مكستاتوس_سيرفير_ليجاسي_سيرفير_ستاتوس": "mcstatus.server.LegacyServer.status",
    "مكستاتوس_موتد_كومبونينتس_بيدروك_فورماتينج": "mcstatus.motd.components.BedrockFormatting",
    "مكستاتوس_موتد_كومبونينتس_بيدروك_مينيكرافت_كولور": "mcstatus.motd.components.BedrockMinecraftColor",
    "مكستاتوس_موتد_كومبونينتس_ترجمة_تاج": "mcstatus.motd.components.TranslationTag",
    "مكستاتوس_موتد_كومبونينتس_جافا_فورماتينج": "mcstatus.motd.components.JavaFormatting",
    "مكستاتوس_موتد_كومبونينتس_جافا_مينيكرافت_كولور": "mcstatus.motd.components.JavaMinecraftColor",
    "مكستاتوس_موتد_كومبونينتس_ويب_كولور": "mcstatus.motd.components.WebColor",
    "مكستاتوس_موتد_كومبونينتس_ويب_كولور_فروم_رجب": "mcstatus.motd.components.WebColor.from_rgb",
    "مكستاتوس_موتد_كومبونينتس_ويب_كولور_فروم_هيكس": "mcstatus.motd.components.WebColor.from_hex",
    "مكستاتوس_موتد_كومبونينتس_ينفاليد_فورماتينج": "mcstatus.motd.components.InvalidFormatting",
    "مكستاتوس_يكسيبتيونس_مكستاتوس_خطأ": "mcstatus.exceptions.McstatusError",
}

MCSTATUS_CONSTS = {
    "مكستاتوس_ريسبونسيس_أساس_TYPE_تشيكينج": "mcstatus.responses.base.TYPE_CHECKING",
    "مكستاتوس_ريسبونسيس_بيدروك_TYPE_تشيكينج": "mcstatus.responses.bedrock.TYPE_CHECKING",
    "مكستاتوس_ريسبونسيس_جافا_TYPE_تشيكينج": "mcstatus.responses.java.TYPE_CHECKING",
    "مكستاتوس_ريسبونسيس_فورج_TYPE_تشيكينج": "mcstatus.responses.forge.TYPE_CHECKING",
    "مكستاتوس_ريسبونسيس_كويري_TYPE_تشيكينج": "mcstatus.responses.query.TYPE_CHECKING",
    "مكستاتوس_ريسبونسيس_ليجاسي_TYPE_تشيكينج": "mcstatus.responses.legacy.TYPE_CHECKING",
    "مكستاتوس_سيرفير_TYPE_تشيكينج": "mcstatus.server.TYPE_CHECKING",
    "مكستاتوس_سيرفير_أساس_جافا_سيرفير_افتراضي_PORT": "mcstatus.server.BaseJavaServer.DEFAULT_PORT",
    "مكستاتوس_سيرفير_بيدروك_ترانسبورت_AUTO": "mcstatus.server.BedrockTransport.AUTO",
    "مكستاتوس_سيرفير_بيدروك_ترانسبورت_راكنيت": "mcstatus.server.BedrockTransport.RAKNET",
    "مكستاتوس_سيرفير_بيدروك_ترانسبورت_نيثيرنيت": "mcstatus.server.BedrockTransport.NETHERNET",
    "مكستاتوس_سيرفير_بيدروك_سيرفير_افتراضي_PORT": "mcstatus.server.BedrockServer.DEFAULT_PORT",
}

IMPORT_MODULES = ['mcstatus', 'mcstatus.exceptions', 'mcstatus.motd.components', 'mcstatus.responses.base', 'mcstatus.responses.bedrock', 'mcstatus.responses.forge', 'mcstatus.responses.java', 'mcstatus.responses.legacy', 'mcstatus.responses.query', 'mcstatus.server']
IMPORT_CHECK = r"(?<![\w.])(?:mcstatus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCSTATUS_HELP = [
    "# mcstatus - مكتبة mcstatus للغة APL",
]

_MCSTATUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcstatus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCSTATUS_CONSTS:
        return MCSTATUS_CONSTS[word]
    if word in MCSTATUS_FUNCS:
        return MCSTATUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCSTATUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCSTATUS_TOKEN.sub(_mcstatus_replace, text)
