from pydantic import BaseModel, ConfigDict, Field


class RobotsRules(BaseModel):
    """robots.txt 解析結果（只取 User-agent: * 區塊）"""
    allow: list[str]
    disallow: list[str]
    sitemaps: list[str]


class ManifestIcon(BaseModel):
    src: str
    sizes: str
    type: str


class Manifest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    name: str
    short_name: str
    start_url: str
    display: str
    scope: str
    icons: list[ManifestIcon] = Field(default_factory=list)


class PageSeo(BaseModel):
    """頁面 HTML 中的 SEO 資訊"""
    url: str
    status: int
    title: str
    h1_count: int
    canonicals: list[str]
    descriptions: list[str]
    og: dict[str, str]
    jsonld_types: list[str]
    jsonld_errors: int
    date_published: str | None = None


class RedirectHop(BaseModel):
    url: str
    status: int
    location: str | None


class CacheHeader(BaseModel):
    url: str
    status: int
    cache_control: str
    directives: dict[str, str]
