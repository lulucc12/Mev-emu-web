#!/usr/bin/env python3
"""Dựng trang chủ hệ sinh thái MEV AI + các trang phụ ứng dụng cho mev.ap.vn.

Trang chủ (/) giới thiệu hệ sinh thái. Nội dung MEV EMU cũ chuyển sang
/mev-emu. Các ứng dụng khác có trang phụ riêng: /ung-dung, /media-mev,
/mevaiv3-flash.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
FB = "https://facebook.com/hoangdvfb24"
ZALO = "https://zalo.me/0877852153"
EMAIL = "contact@mevai.vn"

CSS = """
:root{--bg:#040b1c;--panel:#0a1a3a;--line:rgba(96,165,250,.18);--ink:#eaf2ff;--muted:#9db4d8;--cyan:#22d3ee;--blue:#3b82f6;--mint:#34d399;--amber:#fbbf24;--radius:18px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Be Vietnam Pro",system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(1100px 560px at 85% -120px,rgba(37,99,235,.34),transparent 62%),radial-gradient(800px 420px at 8% 220px,rgba(34,211,238,.14),transparent 60%),linear-gradient(180deg,#050e24 0%,var(--bg) 46%,#03081a 100%);color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:inherit}.wrap{max-width:1080px;margin:0 auto;padding:0 22px}
header{position:sticky;top:0;z-index:50;background:rgba(4,11,28,.88);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:20px;min-height:66px;flex-wrap:wrap;padding:8px 22px}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:900;letter-spacing:.04em}
.logo-mark{width:42px;height:42px;border-radius:12px;background:linear-gradient(145deg,#2563eb,#06b6d4);display:grid;place-items:center;color:#fff;flex:none}
.logo-mark svg{width:22px;height:22px}
.logo small{display:block;font-weight:600;color:var(--muted);letter-spacing:0;font-size:12px}
nav.links{display:flex;gap:16px;flex-wrap:wrap;margin-left:auto}
nav.links a{text-decoration:none;color:var(--muted);font-weight:600;font-size:15px}
nav.links a:hover,nav.links a.active{color:var(--cyan)}
main{padding:44px 0 70px}
.hero{padding:36px 0 10px;text-align:left}
.badge{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:999px;padding:5px 14px;font-size:13px;color:var(--cyan);font-weight:700}
.badge .dot{width:8px;height:8px;border-radius:50%;background:var(--mint);box-shadow:0 0 10px var(--mint)}
h1{font-size:clamp(34px,6vw,58px);line-height:1.14;margin:18px 0 16px;font-weight:900}
h2{font-size:clamp(24px,3.4vw,34px);margin:48px 0 12px;line-height:1.25}
h3{font-size:19px;margin:0 0 8px}
p,li{color:var(--muted)}strong{color:var(--ink)}
.grad{background:linear-gradient(92deg,#60a5fa,#22d3ee 55%,#34d399);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:18px;max-width:860px}
.intro{font-size:17px;max-width:920px}
.btn{display:inline-block;background:linear-gradient(145deg,#2563eb,#06b6d4);color:#fff;text-decoration:none;font-weight:800;padding:13px 24px;border-radius:14px;margin:6px 10px 6px 0}
.btn.ghost{background:transparent;border:1px solid var(--line);color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin:20px 0}
.card{background:linear-gradient(180deg,rgba(13,33,73,.72),rgba(10,26,58,.72));border:1px solid var(--line);border-radius:var(--radius);padding:24px}
.card .tag{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:2px 11px;font-size:12px;color:var(--cyan);font-weight:700;margin-bottom:12px}
.card a.more{color:var(--cyan);font-weight:700;text-decoration:none}
.card a.more:hover{text-decoration:underline}
.chips{display:flex;gap:10px;flex-wrap:wrap;margin:20px 0 4px}
.chip{border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:14px;color:var(--muted)}
.chip b{color:var(--ink)}
.panel{background:linear-gradient(180deg,rgba(13,33,73,.72),rgba(10,26,58,.72));border:1px solid var(--line);border-radius:var(--radius);padding:26px;margin:20px 0}
footer{border-top:1px solid var(--line);padding:34px 0 44px;color:var(--muted)}
footer .cols{display:flex;gap:34px;flex-wrap:wrap}footer a{color:var(--muted);text-decoration:none;display:block;margin:6px 0}footer a:hover{color:var(--cyan)}
.small{font-size:14px}
@media(max-width:640px){nav.links{margin-left:0;gap:12px}nav.links a{font-size:14px}main{padding:30px 0 54px}.grid{grid-template-columns:1fr}}
"""

NAV = [("/", "Hệ sinh thái"), ("/ung-dung", "Ứng dụng"), ("/mevaiv3-flash", "mevaiv3-flash"),
       ("/media-mev", "Media MEV"), ("/mev-emu", "MEV EMU"),
       ("https://www.crisisshield.biz.vn", "Crisis Shield"), ("/lien-he", "Liên hệ")]

LOGO_SVG = ('<svg viewBox="0 0 24 24" fill="none" aria-hidden="true">'
            '<path d="M5 3.5 20 12 5 20.5Z" fill="#fff" opacity=".92"/>'
            '<circle cx="17.5" cy="5" r="2.2" fill="#fbbf24"/></svg>')


def shell(slug, title, desc, body):
    links = ""
    for url, text in NAV:
        active = ' class="active"' if url == "/" + slug or (slug == "index" and url == "/") else ""
        ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        links += f'<a href="{url}"{active}{ext}>{text}</a>'
    return f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="dark" />
<meta name="description" content="{desc}" />
<link rel="icon" href="data:," />
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap nav">
<a class="logo" href="/"><span class="logo-mark">{LOGO_SVG}</span><span>MEV AI<small>Hệ sinh thái của Hoàng Nguyễn</small></span></a>
<nav class="links">{links}</nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap cols">
<div><a class="logo" href="/"><span class="logo-mark">{LOGO_SVG}</span><span>MEV AI<small>Một người, một hệ thống, nhiều sức mạnh</small></span></a>
<p class="small">Hệ sinh thái công nghệ và truyền thông do Hoàng Nguyễn sáng lập.</p></div>
<div><strong>Hệ sinh thái</strong><a href="/">Giới thiệu</a><a href="/mevaiv3-flash">Model mevaiv3-flash</a><a href="/ung-dung">Ứng dụng</a></div>
<div><strong>Sản phẩm</strong><a href="/media-mev">Media MEV</a><a href="/mev-emu">MEV EMU</a><a href="https://www.crisisshield.biz.vn" target="_blank" rel="noopener">Crisis Shield</a></div>
<div><strong>Liên hệ</strong><a href="{FB}" target="_blank" rel="noopener">Facebook Hoàng Nguyễn</a><a href="{ZALO}" target="_blank" rel="noopener">Zalo 0877 852 153</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></footer>
</body>
</html>
"""


def write(slug, title, desc, body):
    name = "index.html" if slug == "index" else f"{slug}.html"
    (ROOT / name).write_text(shell(slug, title, desc, body), encoding="utf-8")
    print("wrote", name)


# --- Trang MEV EMU: chuyển nội dung trang chủ cũ sang /mev-emu ---
old = (ROOT / "index.html").read_text(encoding="utf-8")
if "Trình quản lý tạo" in old and "Hệ sinh thái" not in old.split("</header>")[0]:
    emu = old
    emu = emu.replace('<a class="logo" href="#" aria-label="MEV EMU">',
                      '<a class="logo" href="/mev-emu" aria-label="MEV EMU">')
    emu = emu.replace('<nav class="nav-links" aria-label="Điều hướng chính">',
                      '<nav class="nav-links" aria-label="Điều hướng chính">\n      <a href="/">Hệ sinh thái MEV AI</a>\n      <a href="/ung-dung">Ứng dụng</a>')
    emu = emu.replace("MEV EMU &middot; mev.ap.vn", "MEV EMU &middot; một sản phẩm của MEV AI")
    emu = emu.replace('<a href="/tinh-nang">Tính năng</a>',
                      '<a href="/">Hệ sinh thái MEV AI</a><a href="/ung-dung">Ứng dụng</a><a href="/mev-emu">MEV EMU</a><a href="/tinh-nang">Tính năng</a>', 1)
    (ROOT / "mev-emu.html").write_text(emu, encoding="utf-8")
    print("wrote mev-emu.html (from old homepage)")
else:
    print("mev-emu.html: old homepage already replaced, keeping existing file")


INTRO = """<strong>MEV AI</strong> là hệ sinh thái công nghệ và truyền thông do <strong>Hoàng Nguyễn</strong> sáng lập,
được xây dựng theo mô hình một người điều hành cùng đội ngũ AI Agent chuyên môn hóa. Điểm cốt lõi của hệ sinh thái là
<strong>mevaiv3-flash</strong> — mô hình AI riêng của MEV AI, được cung cấp qua API tương thích chuẩn OpenAI để tích hợp
vào ứng dụng, website và các hệ thống tự động hóa. Xung quanh nền tảng này là các mảng sản xuất nội dung và video dưới
thương hiệu <strong>HOANGVPN</strong>, ứng dụng <strong>Media MEV</strong> tích hợp trợ lý MEV AI, phần mềm giả lập
Android <strong>MEV EMU</strong>, nền tảng bảo vệ danh tiếng và xử lý khủng hoảng truyền thông
<strong>Crisis Shield</strong>, cùng nhiều công cụ tiện ích phục vụ cá nhân, nhà sáng tạo nội dung và doanh nghiệp."""

write("index", "MEV AI — Hệ sinh thái công nghệ và truyền thông của Hoàng Nguyễn",
      "MEV AI là hệ sinh thái công nghệ và truyền thông của Hoàng Nguyễn: model AI riêng mevaiv3-flash qua API tương thích OpenAI, ứng dụng Media MEV, giả lập Android MEV EMU, Crisis Shield và nội dung HOANGVPN.",
f"""
<section class="hero">
<span class="badge"><span class="dot"></span>MEV AI · mev.ap.vn</span>
<h1>Một người, một hệ thống,<br /><span class="grad">nhiều sức mạnh</span></h1>
<p class="intro">{INTRO}</p>
<p class="intro">MEV AI hướng tới việc biến trí tuệ nhân tạo thành một đội ngũ làm việc thực tế: nghiên cứu nhanh hơn,
sản xuất nội dung hiệu quả hơn, vận hành hệ thống liên tục và giải quyết những công việc cụ thể trong đời sống số.
MEV AI không chỉ ứng dụng AI để tạo nội dung, mà còn xây dựng mô hình, quy trình, phần mềm và dịch vụ có khả năng
vận hành, kiểm chứng và phát triển bền vững trong thực tế.</p>
<p><a class="btn" href="/ung-dung">Khám phá ứng dụng</a><a class="btn ghost" href="/mevaiv3-flash">Model mevaiv3-flash</a></p>
<div class="chips">
<span class="chip"><b>mevaiv3-flash</b> · model AI riêng</span>
<span class="chip"><b>API</b> tương thích OpenAI</span>
<span class="chip"><b>AI Agent</b> chuyên môn hóa</span>
<span class="chip"><b>Phần mềm</b> + nội dung + dịch vụ</span>
</div>
</section>

<h2>Hệ sinh thái <span class="grad">MEV AI</span> gồm những gì?</h2>
<div class="grid">
<div class="card"><span class="tag">Model AI riêng</span><h3>mevaiv3-flash</h3>
<p>Mô hình AI riêng của MEV AI, cung cấp qua API tương thích chuẩn OpenAI để tích hợp vào ứng dụng, website,
chatbot và hệ thống tự động hóa.</p><a class="more" href="/mevaiv3-flash">Tìm hiểu model →</a></div>

<div class="card"><span class="tag">Ứng dụng</span><h3>Media MEV</h3>
<p>Ứng dụng tích hợp trợ lý MEV AI trên Android và Windows: trò chuyện, hỗ trợ công việc và kết nối các dịch vụ
trong hệ sinh thái MEV.</p><a class="more" href="/media-mev">Xem Media MEV →</a></div>

<div class="card"><span class="tag">Phần mềm PC</span><h3>MEV EMU</h3>
<p>Trình quản lý tạo điện thoại Android trên PC: nhiều máy, mỗi máy một thông số, một proxy, một danh tính riêng,
quản lý tập trung trong một bảng điều khiển.</p><a class="more" href="/mev-emu">Xem MEV EMU →</a></div>

<div class="card"><span class="tag">Dịch vụ</span><h3>Crisis Shield</h3>
<p>Nền tảng bảo vệ danh tiếng và xử lý khủng hoảng truyền thông: khôi phục tài khoản, gỡ nội dung vi phạm,
cảnh báo lừa đảo và bảo mật mạng xã hội.</p>
<a class="more" href="https://www.crisisshield.biz.vn" target="_blank" rel="noopener">Vào Crisis Shield →</a></div>

<div class="card"><span class="tag">Nội dung</span><h3>HOANGVPN</h3>
<p>Thương hiệu nội dung của Hoàng Nguyễn: video kiến thức, tin tức công nghệ và AI, giải thích các hệ thống phức tạp
bằng hình ảnh trực quan, số liệu kiểm chứng.</p><a class="more" href="#noi-dung">Mảng nội dung →</a></div>

<div class="card"><span class="tag">Tiện ích</span><h3>Ứng dụng tiện ích MEV</h3>
<p>Các công cụ nhỏ giải quyết việc thật: dịch thuật trên thiết bị, chặn cuộc gọi rác và những tiện ích đang
được phát triển trong hệ sinh thái.</p><a class="more" href="/ung-dung">Danh sách ứng dụng →</a></div>
</div>

<div class="panel">
<h2 style="margin-top:0">Cách MEV AI vận hành</h2>
<p>Thay vì một chatbot trả lời chung chung, MEV AI tổ chức công việc như một đội ngũ: mỗi AI Agent đảm nhiệm một
chuyên môn — nghiên cứu, viết, dựng hình, kiểm chứng, vận hành hệ thống — dưới sự điều phối và chịu trách nhiệm
cuối cùng của Hoàng Nguyễn. Sản phẩm nào cũng phải chạy thật, đo được và kiểm chứng được trước khi giới thiệu
ra ngoài; giới hạn thật được nói rõ, không thổi phồng.</p>
</div>

<h2 id="noi-dung">Nội dung <span class="grad">HOANGVPN</span></h2>
<p class="lead">Video kiến thức và tin công nghệ là nơi hệ sinh thái MEV AI thử nghiệm quy trình sản xuất bằng
AI Agent trong thực tế: nghiên cứu nguồn thật, kịch bản có trục lập luận, hình chuyển động khớp lời dẫn và số liệu
vẽ đúng từng con số. Đây cũng là kênh chia sẻ kinh nghiệm ứng dụng AI cho cộng đồng Việt Nam.</p>

<div class="panel">
<h2 style="margin-top:0">Liên hệ MEV AI</h2>
<p>Cần tích hợp model <strong>mevaiv3-flash</strong>, dùng thử ứng dụng hoặc hợp tác sản xuất nội dung?
Liên hệ trực tiếp <a href="{FB}" target="_blank" rel="noopener"><strong>Facebook Hoàng Nguyễn</strong></a>,
<a href="{ZALO}" target="_blank" rel="noopener"><strong>Zalo 0877 852 153</strong></a> hoặc email
<a href="mailto:{EMAIL}"><strong>{EMAIL}</strong></a>.</p>
</div>
""")

write("ung-dung", "Ứng dụng — MEV AI",
      "Các ứng dụng trong hệ sinh thái MEV AI: Media MEV, MEV EMU, MEV Dịch Local, Chặn Đầu Số và dịch vụ Crisis Shield.",
f"""
<span class="badge"><span class="dot"></span>Ứng dụng MEV AI</span>
<h1>Ứng dụng trong <span class="grad">hệ sinh thái MEV AI</span></h1>
<p class="lead">Mỗi ứng dụng giải quyết một việc cụ thể và có trang giới thiệu riêng. Trang chủ mev.ap.vn là nơi
giới thiệu toàn bộ hệ sinh thái; chi tiết tính năng, tải về và hỗ trợ nằm ở từng trang ứng dụng bên dưới.</p>
<div class="grid">
<div class="card"><span class="tag">Android · Windows</span><h3>Media MEV</h3>
<p>Ứng dụng tích hợp trợ lý MEV AI: trò chuyện, hỗ trợ công việc và kết nối dịch vụ MEV trên điện thoại và máy tính.</p>
<a class="more" href="/media-mev">Trang Media MEV →</a></div>

<div class="card"><span class="tag">Windows</span><h3>MEV EMU</h3>
<p>Trình quản lý tạo điện thoại Android trên PC, mỗi máy một proxy và danh tính riêng, thao tác hàng loạt.</p>
<a class="more" href="/mev-emu">Trang MEV EMU →</a></div>

<div class="card"><span class="tag">Model AI · API</span><h3>mevaiv3-flash</h3>
<p>Model AI riêng của MEV AI qua API tương thích chuẩn OpenAI, tích hợp vào ứng dụng và hệ thống tự động hóa của bạn.</p>
<a class="more" href="/mevaiv3-flash">Trang mevaiv3-flash →</a></div>

<div class="card"><span class="tag">Dịch vụ web</span><h3>Crisis Shield</h3>
<p>Khôi phục tài khoản, gỡ nội dung vi phạm, cảnh báo lừa đảo và bảo mật mạng xã hội.</p>
<a class="more" href="https://www.crisisshield.biz.vn" target="_blank" rel="noopener">Vào Crisis Shield →</a></div>

<div class="card"><span class="tag">Đang thử nghiệm</span><h3>MEV Dịch Local</h3>
<p>Dịch thuật chạy ngay trên thiết bị, dùng được cả khi không có mạng — phù hợp đi du lịch và nơi sóng yếu.</p>
<p class="small">Đang thử nghiệm trên máy thật, chưa phát hành công khai.</p></div>

<div class="card"><span class="tag">Đang thử nghiệm</span><h3>Chặn Đầu Số</h3>
<p>Chặn cuộc gọi rác theo đầu số và danh sách tự chọn, gọn nhẹ, không cần tài khoản.</p>
<p class="small">Đang thử nghiệm trên máy thật, chưa phát hành công khai.</p></div>
</div>
<p>Muốn dùng thử hoặc góp ý ứng dụng, liên hệ <a href="{ZALO}" target="_blank" rel="noopener"><strong>Zalo 0877 852 153</strong></a>
hoặc <a href="{FB}" target="_blank" rel="noopener"><strong>Facebook Hoàng Nguyễn</strong></a>.</p>
""")

write("media-mev", "Media MEV — Ứng dụng trợ lý MEV AI",
      "Media MEV là ứng dụng tích hợp trợ lý MEV AI trên Android và Windows, thuộc hệ sinh thái MEV AI của Hoàng Nguyễn.",
f"""
<span class="badge"><span class="dot"></span>Ứng dụng · Android và Windows</span>
<h1>Media MEV — <span class="grad">trợ lý MEV AI</span> trong túi bạn</h1>
<p class="lead">Media MEV là ứng dụng của hệ sinh thái MEV AI, tích hợp trợ lý MEV AI để trò chuyện, hỏi đáp,
soạn nội dung và hỗ trợ công việc hằng ngày trên điện thoại Android và máy tính Windows.</p>
<div class="grid">
<div class="card"><h3>Trò chuyện với MEV AI</h3><p>Hỏi đáp, viết lại văn bản, lên ý tưởng, tóm tắt và hỗ trợ học tập,
công việc bằng tiếng Việt tự nhiên.</p></div>
<div class="card"><h3>Đồng bộ điện thoại và máy tính</h3><p>Bắt đầu cuộc trò chuyện trên điện thoại, tiếp tục trên
máy tính Windows với cùng lịch sử hội thoại.</p></div>
<div class="card"><h3>Thuộc hệ sinh thái MEV</h3><p>Kết nối với các sản phẩm và dịch vụ khác của MEV AI khi cần
hỗ trợ sâu hơn, từ nội dung đến bảo mật tài khoản.</p></div>
</div>
<div class="panel"><h2 style="margin-top:0">Nhận bản dùng thử</h2>
<p>Media MEV đang phát hành thử nghiệm giới hạn. Liên hệ
<a href="{ZALO}" target="_blank" rel="noopener"><strong>Zalo 0877 852 153</strong></a> hoặc
<a href="{FB}" target="_blank" rel="noopener"><strong>Facebook Hoàng Nguyễn</strong></a> để nhận bản cài đặt
và hướng dẫn sử dụng.</p></div>
<p><a class="btn ghost" href="/ung-dung">← Tất cả ứng dụng</a><a class="btn ghost" href="/">Hệ sinh thái MEV AI</a></p>
""")

write("mevaiv3-flash", "mevaiv3-flash — Model AI riêng của MEV AI",
      "mevaiv3-flash là mô hình AI riêng của MEV AI, cung cấp qua API tương thích chuẩn OpenAI để tích hợp vào ứng dụng, website và hệ thống tự động hóa.",
f"""
<span class="badge"><span class="dot"></span>Model AI riêng · API tương thích OpenAI</span>
<h1>mevaiv3-flash — <span class="grad">model AI riêng</span> của MEV AI</h1>
<p class="lead"><strong>mevaiv3-flash</strong> là mô hình AI riêng trong hệ sinh thái MEV AI của Hoàng Nguyễn,
được cung cấp qua API tương thích chuẩn OpenAI. Ứng dụng, website, chatbot và hệ thống tự động hóa đang dùng
chuẩn OpenAI có thể tích hợp mevaiv3-flash mà không phải viết lại toàn bộ mã nguồn.</p>
<div class="grid">
<div class="card"><h3>Tích hợp chuẩn OpenAI</h3><p>Dán Base URL và API key vào ứng dụng hỗ trợ OpenAI-compatible
như Chatbox, OpenClaw hoặc mã nguồn của chính bạn.</p></div>
<div class="card"><h3>Tiếng Việt và công việc thật</h3><p>Hỏi đáp, viết nội dung, phân tích, hỗ trợ lập trình và
xử lý công việc hằng ngày bằng tiếng Việt tự nhiên.</p></div>
<div class="card"><h3>Đội ngũ AI Agent phía sau</h3><p>Không chỉ một model trả lời: mevaiv3-flash nằm trong hệ thống
AI Agent chuyên môn hóa của MEV AI, có quy trình kiểm chứng trước khi trả kết quả.</p></div>
</div>
<div class="panel"><h2 style="margin-top:0">Nhận API key dùng thử</h2>
<p>API key cấp theo từng người dùng để kiểm soát chất lượng và chống lạm dụng. Liên hệ
<a href="{ZALO}" target="_blank" rel="noopener"><strong>Zalo 0877 852 153</strong></a>,
<a href="{FB}" target="_blank" rel="noopener"><strong>Facebook Hoàng Nguyễn</strong></a> hoặc email
<a href="mailto:{EMAIL}"><strong>{EMAIL}</strong></a>, nói rõ bạn định tích hợp vào ứng dụng nào để được cấp key
và hướng dẫn cấu hình.</p></div>
<p><a class="btn ghost" href="/">← Hệ sinh thái MEV AI</a><a class="btn ghost" href="/ung-dung">Ứng dụng</a></p>
""")

# --- Sitemap ---
urls = ["/", "/ung-dung", "/mevaiv3-flash", "/media-mev", "/mev-emu",
        "/tinh-nang", "/tai-ve", "/gia-key", "/huong-dan", "/hoi-dap",
        "/lien-he", "/dieu-khoan", "/quyen-rieng-tu", "/phien-ban"]
sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(f"  <url><loc>https://mev.ap.vn{u}</loc></url>\n" for u in urls)
           + "</urlset>\n")
(ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
print("wrote sitemap.xml")
