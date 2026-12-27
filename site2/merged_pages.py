# 27 Dec 2026: city pages consolidated (14 to 4), following Google's spam policies on doorway pages
# and Nithin's notes on location pages. Each old URL points permanently (301) to the page that now
# holds its content. server/.htaccess carries the same list; build.py rewrites internal links with it.
MERGED = {
    'ppc-agency-abu-dhabi': 'digital-marketing-agency-abu-dhabi',
    'seo-agency-abu-dhabi': 'digital-marketing-agency-abu-dhabi',
    'social-media-agency-abu-dhabi': 'digital-marketing-agency-abu-dhabi',
    'web-design-abu-dhabi': 'digital-marketing-agency-abu-dhabi',
    'app-development-abu-dhabi': 'digital-marketing-agency-abu-dhabi',
    'whatsapp-ai-agent-clinics-abu-dhabi': 'healthcare-marketing-agency-abu-dhabi',
    'web-design-sharjah': 'digital-marketing-agency-sharjah',
    'digital-marketing-agency-ajman': 'marketing-agency-uae',
    'digital-marketing-agency-ras-al-khaimah': 'marketing-agency-uae',
}
AR_MERGED = {
    'ar/ppc-abu-dhabi': 'ar/abu-dhabi',
    'ar/seo-abu-dhabi': 'ar/abu-dhabi',
    'ar/web-design-abu-dhabi': 'ar/abu-dhabi',
    'ar/app-development-abu-dhabi': 'ar/abu-dhabi',
}
