# pro-craft

Yapay zekâ ajanlarıyla (Claude Code ve diğerleri) yazılım geliştirirken disiplinli, düzenli, profesyonel,
tasarımı güçlü, backend'i sağlam, ileriye dönük ve güvenlik odaklı çıktı almak için bir Claude Code plugin
marketplace'i.

Kurallar Anthropic'in resmî dokümanlarından ve AI ile gerçek proje çıkaran geliştiricilerin pratiklerinden
derlendi. Her kuralın kaynağı `docs/research/` altında.

## Kurulum

Claude Code içinde:

```text
/plugin marketplace add ozcelikcode/pro-craft
/plugin install pro-craft@pro-craft
/plugin install pro-craft-mcp@pro-craft      # isteğe bağlı: Playwright + Context7 MCP
```

Terminalden:

```bash
claude plugin marketplace add ozcelikcode/pro-craft
claude plugin install pro-craft@pro-craft
```

Yerelde denemek için: `claude --plugin-dir ./plugins/pro-craft`

## İçerik

### `pro-craft` plugin'i

| Bileşen | Ne işe yarar |
|---|---|
| **working-with-discipline** (skill) | Her iş için çekirdek döngü: anla → spec → plan → küçük doğrulanmış adımlar → kanıt → commit → ders. Bağlam hijyeni, alt ajan kullanımı, uzun görevler, yayın öncesi kontrol listesi |
| **designing-interfaces** (skill) | "Yapay" görünmeyen arayüz: önce yön (DESIGN.md), token'lar, yasaklı varsayılanlar (1. ve 2. nesil AI klişeleri), metin, erişilebilirlik, ekran görüntüsü eleştiri döngüsü. Web ve native ayrıntıları |
| **building-backends** (skill) | Önce sözleşme, net sınırlar, hata maskeleme yok, güvenli migration, gerçek kod yolunda red/green test, gözlemlenebilirlik, performans, AI kaynaklı anti-pattern'ler |
| **securing-code** (skill) | OWASP Top 10:2025 kod aksiyonlarına çevrilmiş hâli, uydurma paket (slopsquatting) kontrolü, sır yönetimi, prompt injection ve "lethal trifecta", 5 dakikalık tehdit modeli |
| **future-proofing** (skill) | ADR'ler, araçtan bağımsız AGENTS.md, bağımlılık ve sürüm politikası, YAGNI, KVKK/GDPR uyumlu tasarım, doğru kalan dokümanlar |
| **delegating-work** (skill) | Başka ajanlara (Codex, Gemini/Antigravity, alt ajanlar) brief yazma ve kanıtla kabul. Brief'e yapıştırılacak hazır kalite blokları |
| **bootstrapping-projects** (skill, yalnızca `/pro-craft:bootstrapping-projects` ile) | Repoya AGENTS.md, CLAUDE.md, DESIGN.md, SPEC.md, ADR ve sır dosyaları için deny kuralları kurar |
| **design-critic** (agent) | Ekran görüntülerini rubrikle puanlar, en fazla 5 somut düzeltme verir |
| **security-reviewer** (agent) | Diff'i OWASP 2025 ve ajan riskleri açısından salt okunur inceler |
| **spec-reviewer** (agent) | Konuşmayı görmemiş taze bir gözle diff'i spec'e karşı kontrol eder |
| **secret-guard** (hook) | Write/Edit içeriğinde yüksek güvenilirlikli sır kalıbı (private key, AWS/GitHub/Anthropic/OpenAI/Stripe/Slack/Google anahtarları) varsa yazmayı engeller |

### `pro-craft-mcp` plugin'i (isteğe bağlı)

| MCP | Neden |
|---|---|
| **Playwright** | Ajanın çalışan arayüzü açıp ekran görüntüsü alması ve akışları test etmesi |
| **Context7** | Kütüphane API'lerini hafızadan değil güncel dokümandan yazmak |

Node.js ve `npx` gerekir. Bu MCP'ler sende zaten kuruluysa bu plugin'i kurma; araçlar iki kez görünür.

**Semgrep MCP** (güvenlik taraması) yerel kurulum ve hesap istediği için paketlenmedi. İstersen:

```bash
claude mcp add --scope user semgrep semgrep mcp
```

## Nasıl kullanılır

- Skill'ler açıklamalarına göre kendiliğinden yüklenir. Elle çağırmak için: `/pro-craft:designing-interfaces`.
- Ajanlar: "security-reviewer ile bu diff'i incele" ya da `@agent-pro-craft:security-reviewer`.
- Yeni projede ilk iş: `/pro-craft:bootstrapping-projects <proje açıklaması>`.

## Tasarım ilkeleri (bu repo için)

- Skill gövdeleri 500 satırın altında; ayrıntılar tek seviye referans dosyalarında.
- Yalnızca modelin bilmediği ya da varsayılan olarak yanlış yaptığı şeyler yazıldı.
- Zorunlu (hook) kurallar en aza indirildi: yalnızca sır koruması. Geri kalanı yönlendirme.
- Zamana bağlı bilgi (model sıralamaları, fiyatlar) konmadı.

## Katkı ve değerlendirme

Yeni kural eklerken: önce skill olmadan modelin nerede hata yaptığını gözle, en az üç senaryo yaz, skill'li ve
skill'siz sonucu karşılaştır. Bulguyu `docs/research/01-findings.md`'ye kaynağıyla ekle.

## Lisans

MIT
