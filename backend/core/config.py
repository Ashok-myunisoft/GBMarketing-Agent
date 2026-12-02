import os
from pathlib import Path
from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BACKEND_DIR.parent / ".env")


class Settings:

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_API_BASE_URL = os.getenv("OPENAI_API_BASE_URL")

    OPENAI_TIMEOUT_SECONDS = int(os.getenv("OPENAI_TIMEOUT_SECONDS", "30"))

    RUNPOD_POLL_ATTEMPTS = int(os.getenv("RUNPOD_POLL_ATTEMPTS", "12"))
    RUNPOD_POLL_BACKOFF_SECONDS = float(os.getenv("RUNPOD_POLL_BACKOFF_SECONDS", "1.0"))
    RUNPOD_POLL_MAX_DELAY_SECONDS = float(os.getenv("RUNPOD_POLL_MAX_DELAY_SECONDS", "8.0"))
    RUNPOD_POLL_TIMEOUT_SECONDS = float(os.getenv("RUNPOD_POLL_TIMEOUT_SECONDS", "120.0"))

    RUNPOD_INPUT_MODE = os.getenv("RUNPOD_INPUT_MODE", "prompt").lower()
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    GEOAPIFY_API_KEY = os.getenv("GEOAPIFY_API_KEY")
    # Off by default: config/geography.CITY_LOCALITIES' static seed list is
    # used for search fan-out unchanged unless this is explicitly turned on.
    # When enabled (and GEOAPIFY_API_KEY is set), services/locality_service.py
    # additionally discovers real suburbs/neighbourhoods for the requested
    # city via Geoapify, so fan-out isn't limited to the hand-picked seed.
    LOCALITY_DISCOVERY_ENABLED = os.getenv("LOCALITY_DISCOVERY_ENABLED", "false").lower() == "true"
    # Bound query fan-out even when a provider knows hundreds of localities.
    # The original city query is always retained in addition to these extras.
    LOCALITY_DISCOVERY_MAX_VARIANTS = max(0, int(os.getenv("LOCALITY_DISCOVERY_MAX_VARIANTS", "5")))
    # Search the city first and add localities only when more coverage is
    # needed.  This cap keeps every individual provider request bounded.
    SEARCH_RESULTS_PER_QUERY = max(1, int(os.getenv("SEARCH_RESULTS_PER_QUERY", "20")))
    FILESURE_API_KEY = os.getenv("FILESURE_API_KEY") or os.getenv("FILE_SURE_API_KEY")

    LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
    LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")

    PLAYWRIGHT_HEADLESS = os.getenv("PLAYWRIGHT_HEADLESS", "true").lower() == "true"
    PLAYWRIGHT_TIMEOUT_MS = int(os.getenv("PLAYWRIGHT_TIMEOUT_MS", "30000"))

    PLAYWRIGHT_ENGINE = os.getenv("PLAYWRIGHT_ENGINE", "rotate").lower()

    # Raised from 3 - each worker now also owns a second, dedicated browser
    # for Tavily's gather() (see EnrichmentAgent.__init__), so RAM/CPU cost
    # roughly doubles per worker added; only raise further with server
    # capacity confirmed. Firecrawl-bound work (GST/turnover, Tavily's own
    # crawl/PDF fetches) won't get any faster from more workers - they all
    # still queue behind the same global FIRECRAWL_MAX_CONCURRENCY /
    # FIRECRAWL_MAX_REQUESTS_PER_MINUTE limiter regardless of worker count.
    # This only helps the non-Firecrawl-bound stages (website crawl, FileSure,
    # LinkedIn, geocoding) overlap across more companies at once.
    ENRICHMENT_CONCURRENCY = max(1, int(os.getenv("ENRICHMENT_CONCURRENCY", "5")))
    ENRICHMENT_MAX_SUPPLEMENTAL_PAGES = max(
        0, int(os.getenv("ENRICHMENT_MAX_SUPPLEMENTAL_PAGES", "2"))
    )
    ENRICHMENT_PLAYWRIGHT_TIMEOUT_MS = max(
        1_000, int(os.getenv("ENRICHMENT_PLAYWRIGHT_TIMEOUT_MS", "15000"))
    )

    ENRICHMENT_LOOKUP_LINKEDIN = os.getenv("ENRICHMENT_LOOKUP_LINKEDIN", "false").lower() == "true"
    ENRICHMENT_LOOKUP_TURNOVER = os.getenv("ENRICHMENT_LOOKUP_TURNOVER", "true").lower() == "true"
   
    ENRICHMENT_LOOKUP_LLM_CONTACT = os.getenv("ENRICHMENT_LOOKUP_LLM_CONTACT", "false").lower() == "true"

    ENRICHMENT_GST_TURNOVER_AI_VALIDATION = os.getenv("ENRICHMENT_GST_TURNOVER_AI_VALIDATION", "true").lower() == "true"

    ENRICHMENT_CONTACT_MIN_CONFIDENCE = int(os.getenv("ENRICHMENT_CONTACT_MIN_CONFIDENCE", "50"))

  
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    TAVILY_API_BASE_URL = os.getenv("TAVILY_API_BASE_URL", "https://api.tavily.com")
    TAVILY_MAX_RESULTS_PER_QUERY = max(1, int(os.getenv("TAVILY_MAX_RESULTS_PER_QUERY", "5")))
 
    TAVILY_SEARCH_CONCURRENCY = max(1, int(os.getenv("TAVILY_SEARCH_CONCURRENCY", "3")))
    TAVILY_MAX_PAGES = max(1, int(os.getenv("TAVILY_MAX_PAGES", "10")))
    TAVILY_MAX_PDFS = max(0, int(os.getenv("TAVILY_MAX_PDFS", "5")))
    TAVILY_MAX_DOCUMENT_CHARS = max(2_000, int(os.getenv("TAVILY_MAX_DOCUMENT_CHARS", "40000")))
    # The RunPod worker has a 24 GB GPU.  Keep the prompt sent for structured
    # extraction materially smaller than the crawl corpus so its KV cache does
    # not turn one company lookup into an out-of-memory request.
    LLM_EXTRACTION_MAX_DOCUMENT_CHARS = max(
        2_000, int(os.getenv("LLM_EXTRACTION_MAX_DOCUMENT_CHARS", "12000"))
    )
    LLM_EXTRACTION_MAX_TOKENS = max(256, int(os.getenv("LLM_EXTRACTION_MAX_TOKENS", "1000")))
    # Optional web-search/PDF enrichment is disabled by default. The core
    # website, registry, GST/turnover, validation, and export paths remain
    # independent of this setting.
    ENRICHMENT_USE_TAVILY_PIPELINE = os.getenv("ENRICHMENT_USE_TAVILY_PIPELINE", "false").lower() == "true"
    ENRICHMENT_TAVILY_MIN_CONFIDENCE = int(os.getenv("ENRICHMENT_TAVILY_MIN_CONFIDENCE", "80"))
    ENRICHMENT_TAVILY_MAX_RETRIES = max(0, int(os.getenv("ENRICHMENT_TAVILY_MAX_RETRIES", "1")))


    # FIRECRAWL_API_KEY is the Firecrawl Cloud bearer token used exclusively
    # for GST/turnover *search* (POST https://api.firecrawl.dev/v2/search -
    # see services/gst_turnover_enrichment/firecrawl_cloud_search.py). It is
    # never sent to the self-hosted instance below, which does not require a
    # key at all - only FIRECRAWL_API_URL needs to point at it for *scraping*
    # (services/gst_turnover_enrichment/firecrawl_client.py's .scrape()).
    FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")
    FIRECRAWL_API_URL = os.getenv("FIRECRAWL_API_URL", "http://217.217.249.121:3002")
    # Raised from the original 2/60 (then 4/120) - large batches (hundreds of
    # companies) were bottlenecked almost entirely on this shared global
    # gate, since it throttles every worker/company identically regardless
    # of ENRICHMENT_CONCURRENCY. 200/min needs enough concurrent in-flight
    # slots to actually be reachable (at ~2s/call, sustaining ~3.3 req/sec
    # needs roughly 6-8 concurrent requests in flight on average) - hence
    # concurrency raised alongside it, not left behind. Re-tune (via the env
    # vars) against whatever this actually does to the self-hosted
    # instance's own error/latency rate; a rising rate of RATE_LIMITED/
    # timeout errors in the [FIRECRAWL] logs means back off, since a failed
    # call silently costs data quality (an empty result), not just time.
    FIRECRAWL_MAX_CONCURRENCY = max(1, int(os.getenv("FIRECRAWL_MAX_CONCURRENCY", "8")))
    FIRECRAWL_MAX_REQUESTS_PER_MINUTE = max(1, int(os.getenv("FIRECRAWL_MAX_REQUESTS_PER_MINUTE", "200")))
    FIRECRAWL_MAX_RETRIES = max(0, int(os.getenv("FIRECRAWL_MAX_RETRIES", "1")))
    FIRECRAWL_TIMEOUT_SECONDS = max(1, int(os.getenv("FIRECRAWL_TIMEOUT_SECONDS", "30")))
    FIRECRAWL_TIMEOUT_MS = max(
        1_000,
        int(os.getenv("FIRECRAWL_TIMEOUT_MS", str(FIRECRAWL_TIMEOUT_SECONDS * 1000))),
    )
    FIRECRAWL_MAX_PAGES = max(1, int(os.getenv("FIRECRAWL_MAX_PAGES", "5")))
    FIRECRAWL_MAX_PDFS_PER_PAGE = max(0, int(os.getenv("FIRECRAWL_MAX_PDFS_PER_PAGE", "2")))
    # GST/turnover company-name fallback.  These limits are intentionally
    # separate from the broader discovery/enrichment pipeline.
    # Lowered from 4/3 - a company genuinely absent from every source (the
    # worst case, common for small/obscure MSME leads) previously cost up to
    # 3 queries x (1 search + 3 scrapes) = 12 Firecrawl calls per field, 24
    # across both fields. This halves that ceiling to ~12 total, trading a
    # real but modest chance of missing GST/turnover for a company that only
    # the 3rd query/3rd result URL would have found, for materially less
    # worst-case time per company at batch scale.
    MAX_SEARCH_QUERIES_PER_FIELD = max(1, int(os.getenv("MAX_SEARCH_QUERIES_PER_FIELD", "2")))
    MAX_RESULT_URLS_PER_FIELD = max(1, int(os.getenv("MAX_RESULT_URLS_PER_FIELD", "2")))
    MAX_FIRECRAWL_PAGES_PER_COMPANY = max(1, int(os.getenv("MAX_FIRECRAWL_PAGES_PER_COMPANY", "5")))
    FIRECRAWL_SEARCH_TIMEOUT_SECONDS = max(1, int(os.getenv("FIRECRAWL_SEARCH_TIMEOUT_SECONDS", "30")))
    FIRECRAWL_SEARCH_MAX_RETRIES = max(0, int(os.getenv("FIRECRAWL_SEARCH_MAX_RETRIES", "1")))
    # HTTP 402 means the Cloud Search account has no usable credits.  Pause
    # that provider briefly instead of issuing the same billable-failure
    # request for every remaining company in a batch.
    FIRECRAWL_SEARCH_QUOTA_COOLDOWN_SECONDS = max(
        1, int(os.getenv("FIRECRAWL_SEARCH_QUOTA_COOLDOWN_SECONDS", "300"))
    )

    # Self-hosted SearXNG instance - the search/discovery layer for GST/
    # turnover enrichment only (services/gst_turnover_enrichment/service.py),
    # replacing Firecrawl Cloud Search in that one path. Firecrawl itself is
    # untouched everywhere else (Tavily's PDF/page fetching, GST/turnover's
    # own Crawl4AI-fallback website scrape, etc.) - see FIRECRAWL_API_URL
    # above. In Docker, this resolves via the external `searxng_default`
    # network (see docker-compose.yml); for local dev without that network,
    # override to "http://localhost:8080" (or wherever SearXNG is reachable).
    SEARXNG_URL = os.getenv("SEARXNG_URL", "http://searxng:8080")
    SEARXNG_TIMEOUT_SECONDS = max(1, int(os.getenv("SEARXNG_TIMEOUT_SECONDS", "20")))

    # Crawl4AI is a fallback for GST/turnover only, used when the primary
    # search/scrape doesn't resolve. Its own website-crawl tier is used
    # regardless of the search provider; the search-then-crawl tier now
    # discovers candidate URLs via SearXNG rather than Firecrawl Search.
    CRAWL4AI_ENABLED = os.getenv("CRAWL4AI_ENABLED", "true").lower() == "true"
    CRAWL4AI_TIMEOUT_SECONDS = max(1, int(os.getenv("CRAWL4AI_TIMEOUT_SECONDS", "30")))

    # Gemini API + Google Search grounding for GST/turnover research.
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_RESEARCH_MODEL = os.getenv("GEMINI_RESEARCH_MODEL", "gemini-3.8-flash")
    GEMINI_RESEARCH_TIMEOUT_SECONDS = max(1, int(os.getenv("GEMINI_RESEARCH_TIMEOUT_SECONDS", "60")))
    # Retained for the unused legacy client; GST/turnover now uses Gemini.
    OPENAI_RESEARCH_API_KEY = os.getenv("OPENAI_RESEARCH_API_KEY", "")
    OPENAI_RESEARCH_MODEL = os.getenv("OPENAI_RESEARCH_MODEL", "gpt-4.1-mini")
    OPENAI_RESEARCH_TIMEOUT_SECONDS = max(1, int(os.getenv("OPENAI_RESEARCH_TIMEOUT_SECONDS", "60")))
    GST_TURNOVER_CACHE_TTL_SECONDS = max(
        60, int(os.getenv("GST_TURNOVER_CACHE_TTL_SECONDS", str(7 * 24 * 60 * 60)))
    )


    DATABASE_URL = os.getenv("DATABASE_URL")
    # Separate, read-only source for lead discovery. Do not reuse DATABASE_URL:
    # it belongs to the existing TLead/Mautic persistence paths.
    DISCOVERED_COMPANIES_DATABASE_URL = os.getenv("DISCOVERED_COMPANIES_DATABASE_URL")
    # Discovery Agent endpoint used by the dashboard's Total companies card.
    DISCOVERY_COMPANY_STATS_URL = os.getenv(
        "DISCOVERY_COMPANY_STATS_URL",
        "http://156.67.105.109:8041/stats/companies/hourly?hours=24",
    )

    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
    POSTGRES_DB = os.getenv("POSTGRES_DB", "marketing_agent")
    POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")

    EXCEL_TEMPLATE_PATH: str = "templates/LeadImport_template.xlsx"
    EXCEL_TEMPLATE_HEADER_ROW: int | None = None

    # Mautic campaign that newly scraped/validated leads are added to when a
    # completed job is pushed to Mautic (see services/mautic/outreach_service.py).
    # Default 135 = "15 ERP Signs", the only currently-published campaign in
    # this Mautic instance - Mautic only sends emails for published campaigns.
    MAUTIC_OUTREACH_CAMPAIGN_ID = int(
        os.getenv("MAUTIC_OUTREACH_CAMPAIGN_ID", "135")
    )

    # GoodBooks CRM authentication and bulk import settings.
    ERP_LOGIN_URL = os.getenv("ERP_LOGIN_URL", "https://api-live.goodbookserp.in")
    ERP_AUTH_PATH = os.getenv("ERP_AUTH_PATH", "/fws/Authentication/AuthenticateUserNative")
    CRM_IMPORT_PATH = os.getenv("CRM_IMPORT_PATH", "/ads/Bulk/Import")
    CRM_BULK_ICE_LIST_PATH = os.getenv(
        "CRM_BULK_ICE_LIST_PATH", "/fws/BulkIce/GetSelectListBulkIce/"
    )
    CRM_IMPORT_FILE_TYPE = int(os.getenv("CRM_IMPORT_FILE_TYPE", "0"))
    CRM_REQUEST_TIMEOUT_SECONDS = max(
        5, int(os.getenv("CRM_REQUEST_TIMEOUT_SECONDS", "60"))
    )


settings = Settings()
