#!/usr/bin/env python3
import pathlib
ROOT = pathlib.Path(__file__).parent
DL = "https://drive.google.com/file/d/1o-n7307QVHyrfXZdC52EwAMBfLjxrrUY/view?usp=sharing"
FB = "https://facebook.com/hoangdvfb24"
ZALO = "https://zalo.me/0877852153"

CSS = """
:root{--bg:#040b1c;--panel:#0a1a3a;--line:rgba(96,165,250,.18);--ink:#eaf2ff;--muted:#9db4d8;--cyan:#22d3ee;--blue:#3b82f6;--mint:#34d399;--amber:#fbbf24;--radius:18px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Be Vietnam Pro",system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(1100px 560px at 85% -120px,rgba(37,99,235,.34),transparent 62%),linear-gradient(180deg,#050e24 0%,var(--bg) 46%,#03081a 100%);color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:inherit}.wrap{max-width:980px;margin:0 auto;padding:0 22px}
header{position:sticky;top:0;z-index:50;background:rgba(4,11,28,.88);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:20px;min-height:66px;flex-wrap:wrap;padding:8px 22px}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:900;letter-spacing:.04em}
.logo-mark{width:42px;height:42px;border-radius:12px;background:linear-gradient(145deg,#2563eb,#06b6d4);display:grid;place-items:center;font-size:20px;color:#fff;flex:none}
nav.links{display:flex;gap:16px;flex-wrap:wrap;margin-left:auto}
nav.links a{text-decoration:none;color:var(--muted);font-weight:600;font-size:15px}
nav.links a:hover,nav.links a.active{color:var(--cyan)}
main{padding:44px 0 70px}
h1{font-size:clamp(30px,5vw,44px);line-height:1.2;margin:0 0 14px}
h2{font-size:24px;margin:38px 0 12px}
h3{font-size:18px;margin:24px 0 8px}
p,li{color:var(--muted)}strong{color:var(--ink)}
.lead{font-size:18px;max-width:760px}
.card{background:linear-gradient(180deg,rgba(13,33,73,.72),rgba(10,26,58,.72));border:1px solid var(--line);border-radius:var(--radius);padding:22px;margin:16px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.grid .card{margin:0}
.btn{display:inline-block;background:linear-gradient(145deg,#2563eb,#06b6d4);color:#fff;text-decoration:none;font-weight:800;padding:13px 24px;border-radius:14px;margin:6px 10px 6px 0}
.btn.ghost{background:transparent;border:1px solid var(--line);color:var(--ink)}
.tag{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:3px 12px;font-size:13px;color:var(--cyan);font-weight:700;margin-bottom:12px}
.warn{border-color:rgba(251,191,36,.45)} .warn strong{color:var(--amber)}
table{width:100%;border-collapse:collapse;margin:14px 0}th,td{border-bottom:1px solid var(--line);padding:10px 8px;text-align:left;color:var(--muted)}th{color:var(--ink)}
details{border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:10px 0;background:rgba(10,26,58,.55)}
summary{cursor:pointer;font-weight:700;color:var(--ink)}
footer{border-top:1px solid var(--line);padding:34px 0 44px;color:var(--muted)}
footer .cols{display:flex;gap:34px;flex-wrap:wrap}footer a{color:var(--muted);text-decoration:none;display:block;margin:6px 0}footer a:hover{color:var(--cyan)}
.small{font-size:14px}
@media(max-width:640px){nav.links{margin-left:0;gap:12px}nav.links a{font-size:14px}main{padding:30px 0 54px}}
"""

NAV = [("/", "Hệ sinh thái MEV AI"), ("/ung-dung", "Ứng dụng"), ("/mev-emu", "MEV EMU"), ("/tinh-nang", "Tính năng"), ("/tai-ve", "Tải về"),
       ("/gia-key", "Giá & Key"), ("/huong-dan", "Hướng dẫn"), ("/hoi-dap", "Hỏi đáp"), ("/lien-he", "Liên hệ")]

def page(slug, title, desc, body):
    links = "".join(f'<a href="{u}"{" class=active" if u=="/"+slug else ""}>{t}</a>' for u, t in NAV)
    html = f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="dark" />
<meta name="description" content="{desc}" />
<link rel="icon" href="data:," />
<title>{title} — MEV EMU</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap nav">
<a class="logo" href="/mev-emu"><span class="logo-mark">M</span><span>MEV EMU</span></a>
<nav class="links">{links}</nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap cols">
<div><a class="logo" href="/mev-emu"><span class="logo-mark">M</span><span>MEV EMU</span></a>
<p class="small">Trình quản lý tạo điện thoại Android trên PC — một sản phẩm của <a href="/" style="display:inline">hệ sinh thái MEV AI</a>.</p></div>
<div><strong>MEV EMU</strong><a href="/mev-emu">Giới thiệu MEV EMU</a><a href="/tinh-nang">Tính năng</a><a href="/tai-ve">Tải về</a><a href="/gia-key">Giá &amp; Key</a><a href="/phien-ban">Phiên bản</a></div>
<div><strong>Hỗ trợ</strong><a href="/huong-dan">Hướng dẫn</a><a href="/hoi-dap">Hỏi đáp</a><a href="/lien-he">Báo lỗi &amp; Liên hệ</a></div>
<div><strong>Pháp lý</strong><a href="/dieu-khoan">Điều khoản</a><a href="/quyen-rieng-tu">Quyền riêng tư</a></div>
<div><strong>Liên hệ</strong><a href="{FB}" target="_blank" rel="noopener">Facebook Hoàng Nguyễn</a><a href="{ZALO}" target="_blank" rel="noopener">Zalo 0877 852 153</a></div>
</div></footer>
</body>
</html>
"""
    (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")
    print("wrote", slug)

page("tinh-nang", "Tính năng", "12 tính năng MEV EMU: tạo máy Android, proxy riêng, GPS tùy chỉnh, CH Play thật, cài APK/XAPK, snapshot, thao tác hàng loạt.",
f"""
<span class="tag">MEV EMU v0.4.7</span>
<h1>Tính năng</h1>
<p class="lead">MEV EMU là trình quản lý tạo điện thoại Android trên PC Windows: tạo nhiều máy, mỗi máy một cấu hình, một proxy, một vị trí GPS riêng, quản lý tập trung trong một bảng điều khiển.</p>
<div class="grid">
<div class="card"><h3>Tạo máy theo cấu hình</h3><p>Chọn mẫu máy, RAM, số nhân CPU, dung lượng, độ phân giải khi tạo. Sửa thông số máy đã tạo ngay trong app.</p></div>
<div class="card"><h3>CH Play thật cho máy mới</h3><p>Máy tạo mới dùng ảnh hệ thống có Google Play thật, mở CH Play đăng nhập như máy Android thường.</p></div>
<div class="card"><h3>Proxy riêng từng máy</h3><p>Mỗi máy gắn một proxy HTTP riêng, kiểm tra proxy trước khi chạy, đổi proxy không ảnh hưởng máy khác.</p></div>
<div class="card"><h3>GPS tùy chỉnh</h3><p>Nhập tọa độ bất kỳ, áp vào máy đang chạy và đọc lại vị trí Android báo về để kiểm chứng.</p></div>
<div class="card"><h3>Danh tính thiết bị</h3><p>Tạo và lưu hồ sơ danh tính thiết bị cho từng máy trong app, gồm mẫu máy và IMEI khai báo.</p></div>
<div class="card"><h3>Cài APK và XAPK</h3><p>Cài ứng dụng từ file APK hoặc XAPK vào máy đang chạy bằng một nút trong app.</p></div>
<div class="card"><h3>Bàn phím cứng mặc định</h3><p>Gõ tiếng Việt và phím tắt từ bàn phím PC vào máy Android, không cần bàn phím ảo.</p></div>
<div class="card"><h3>Ảnh màn hình thật</h3><p>Thẻ máy và panel chi tiết hiện ảnh chụp màn hình thật của máy đang chạy.</p></div>
<div class="card"><h3>Snapshot</h3><p>Chụp trạng thái máy và khôi phục lại khi cần, đỡ cài đặt lại từ đầu.</p></div>
<div class="card"><h3>Thao tác hàng loạt</h3><p>Bật, tắt và quản lý nhiều máy cùng lúc thay vì từng máy một.</p></div>
<div class="card"><h3>Nhật ký và key</h3><p>Nhật ký hoạt động rõ ràng, app hiện đúng phiên bản và trạng thái key cùng số ngày còn lại.</p></div>
<div class="card"><h3>Tự cập nhật và báo lỗi</h3><p>App tự kiểm tra phiên bản mới, có menu Báo cáo lỗi và Liên hệ ngay trong app.</p></div>
</div>
<div class="card warn"><h2 style="margin-top:0">Giới hạn thật, nói rõ trước</h2>
<ul>
<li><strong>Danh tính trong app:</strong> hồ sơ danh tính/IMEI đặt trong app chưa được chứng minh là hiện đúng bên trong Android cho mọi ứng dụng đọc. Đừng dựa vào tính năng này cho việc cần danh tính phần cứng thật.</li>
<li><strong>Proxy SOCKS5:</strong> chưa hỗ trợ trực tiếp, hiện dùng proxy HTTP. Máy nào cần SOCKS5 hãy liên hệ trước khi mua key.</li>
<li><strong>Chống phát hiện máy ảo:</strong> app có cơ chế giảm dấu hiệu máy ảo ở mức cơ bản, nhưng <strong>không hứa qua mặt kiểm tra như điện thoại thật</strong> và không qua được chứng thực phần cứng kiểu Play Integrity. Ứng dụng nào kiểm tra sâu vẫn có thể nhận ra máy ảo.</li>
<li><strong>Hiệu năng:</strong> số máy chạy cùng lúc phụ thuộc RAM và CPU của PC. Máy yếu nên chạy ít máy, cấu hình nhẹ.</li>
</ul></div>
<p><a class="btn" href="/tai-ve">Tải MEV EMU v0.4.7</a><a class="btn ghost" href="/gia-key">Xem Giá &amp; Key</a></p>
""")

page("tai-ve", "Tải về", "Tải MEV EMU v0.4.7 cho Windows, yêu cầu hệ thống và lưu ý cài đặt.",
f"""
<span class="tag">Phiên bản hiện tại v0.4.7</span>
<h1>Tải về MEV EMU</h1>
<p class="lead">Bản v0.4.7: CH Play thật cho máy mới, bàn phím cứng mặc định, cài được APK và XAPK. App tự kiểm tra cập nhật qua trang này, bản tải về luôn khớp phiên bản app báo.</p>
<div class="card">
<p><strong>Phiên bản:</strong> 0.4.7 &nbsp;·&nbsp; <strong>Nền tảng:</strong> Windows 64-bit &nbsp;·&nbsp; <strong>Gói tải:</strong> MEV-EMU-v047.zip qua Google Drive</p>
<p><a class="btn" href="{DL}" target="_blank" rel="noopener">Tải MEV EMU v0.4.7</a><a class="btn ghost" href="/huong-dan">Hướng dẫn cài đặt</a></p>
<p class="small">Tải xong giải nén toàn bộ thư mục rồi chạy file MEV-EMU.exe. Không chạy trực tiếp trong file zip.</p>
</div>
<h2>Yêu cầu hệ thống</h2>
<table>
<tr><th>Hạng mục</th><th>Tối thiểu</th><th>Khuyến nghị</th></tr>
<tr><td>Hệ điều hành</td><td>Windows 10/11 64-bit</td><td>Windows 11 64-bit</td></tr>
<tr><td>CPU</td><td>4 nhân, bật ảo hóa VT-x/AMD-V trong BIOS</td><td>6 nhân trở lên</td></tr>
<tr><td>RAM</td><td>8 GB chạy 1 máy nhẹ</td><td>16 GB trở lên cho nhiều máy</td></tr>
<tr><td>Ổ đĩa</td><td>Trống 20 GB, ưu tiên SSD</td><td>SSD trống 50 GB trở lên</td></tr>
<tr><td>Mạng</td><td>Internet để kích hoạt key và tải ứng dụng</td><td>Kết nối ổn định, proxy riêng nếu cần</td></tr>
</table>
<h2>Lưu ý khi cài</h2>
<ul>
<li>Bật ảo hóa phần cứng trong BIOS nếu máy Android không khởi động được.</li>
<li>Phần mềm diệt virus có thể cảnh báo file mới chưa có chữ ký số phổ biến. Chỉ tải từ trang này hoặc link Drive chính thức ở trên.</li>
<li>Cần key kích hoạt để dùng đầy đủ. Xem trang <a href="/gia-key">Giá &amp; Key</a> hoặc liên hệ Zalo 0877 852 153 để được cấp key dùng thử giới hạn.</li>
<li>Đang dùng bản cũ: app tự báo khi có bản mới, tải gói mới giải nén đè theo hướng dẫn trong app để giữ dữ liệu máy đã tạo.</li>
</ul>
<p><a class="btn ghost" href="/phien-ban">Lịch sử phiên bản</a></p>
""")

page("gia-key", "Giá & Key", "Key kích hoạt MEV EMU: liên hệ mua key và dùng thử giới hạn qua Zalo/Facebook.",
f"""
<span class="tag">Dùng thử giới hạn</span>
<h1>Giá &amp; Key kích hoạt</h1>
<p class="lead">MEV EMU đang ở giai đoạn dùng thử giới hạn và bán key theo liên hệ trực tiếp. Bảng giá công khai chính thức chưa chốt, trang này không đăng giá dự kiến. Liên hệ để nhận báo giá đúng gói bạn cần và key dùng thử nếu còn suất.</p>
<div class="grid">
<div class="card"><h3>Key dùng thử</h3><p>Cấp theo từng người dùng, gắn thiết bị, có thời hạn rõ trong app. Key thử đợt hiện tại hết hạn <strong>26/12/2026</strong>; sau mốc này liên hệ để được gia hạn hoặc cấp key mới.</p></div>
<div class="card"><h3>Key chính thức</h3><p>Báo giá theo số máy chạy đồng thời, thời hạn và nhu cầu hỗ trợ. Giá chốt trực tiếp khi liên hệ, thanh toán xong nhận key kích hoạt trong app.</p></div>
<div class="card"><h3>Hỗ trợ cài đặt</h3><p>Hỗ trợ cài lần đầu, tạo máy đầu tiên, đặt proxy và GPS qua Zalo/Facebook.</p></div>
</div>
<h2>Cách nhận key</h2>
<ol>
<li>Liên hệ <a href="{ZALO}" target="_blank" rel="noopener">Zalo 0877 852 153</a> hoặc <a href="{FB}" target="_blank" rel="noopener">Facebook Hoàng Nguyễn</a>, nói rõ cấu hình PC và số máy muốn chạy.</li>
<li>Nhận báo giá hoặc key dùng thử giới hạn, tải app ở trang <a href="/tai-ve">Tải về</a>.</li>
<li>Mở app, nhập key ở mục kích hoạt. App hiện đúng trạng thái key và số ngày còn lại.</li>
<li>Đổi PC hoặc key hết hạn: liên hệ lại để chuyển/gia hạn theo điều kiện đã thỏa thuận khi cấp key.</li>
</ol>
<div class="card warn"><strong>Nói rõ trước khi mua:</strong>
<ul>
<li>Không hứa máy ảo qua mặt mọi kiểm tra như điện thoại thật, không qua được chứng thực phần cứng kiểu Play Integrity.</li>
<li>Proxy SOCKS5 chưa hỗ trợ trực tiếp, hiện dùng proxy HTTP.</li>
<li>Danh tính/IMEI đặt trong app chưa chứng minh hiện đúng bên trong Android cho mọi ứng dụng.</li>
<li>Không chia sẻ hoặc bán lại key. Key gắn thiết bị, chia sẻ có thể bị thu hồi.</li>
</ul></div>
<p><a class="btn" href="{ZALO}" target="_blank" rel="noopener">Liên hệ Zalo nhận key</a><a class="btn ghost" href="{FB}" target="_blank" rel="noopener">Liên hệ Facebook</a></p>
""")

page("huong-dan", "Hướng dẫn", "Hướng dẫn cài MEV EMU, kích hoạt key, tạo máy Android đầu tiên, cài APK/XAPK, proxy, GPS và xử lý lỗi thường gặp.",
f"""
<span class="tag">Bắt đầu nhanh</span>
<h1>Hướng dẫn cài đặt và sử dụng</h1>
<h2>1. Tải và mở app</h2>
<ol><li>Vào trang <a href="/tai-ve">Tải về</a>, tải gói MEV-EMU-v047.zip.</li>
<li>Giải nén toàn bộ vào một thư mục trên ổ SSD, ví dụ <strong>D:\\MEV-EMU</strong>. Không chạy trong file zip.</li>
<li>Chạy <strong>MEV-EMU.exe</strong>. Windows hỏi quyền chạy file mới thì chọn chạy tiếp nếu file tải từ trang chính thức này.</li></ol>
<h2>2. Kích hoạt key</h2>
<ol><li>Nhận key qua <a href="{ZALO}" target="_blank" rel="noopener">Zalo 0877 852 153</a> hoặc <a href="{FB}" target="_blank" rel="noopener">Facebook</a>.</li>
<li>Trong app mở mục kích hoạt, dán key và xác nhận. Chân app hiện trạng thái key và số ngày còn lại.</li>
<li>Kích hoạt lỗi: kiểm tra mạng, nhập đúng key không thừa khoảng trắng, rồi xem mục xử lý lỗi bên dưới.</li></ol>
<h2>3. Tạo máy Android đầu tiên</h2>
<ol><li>Bấm tạo máy, chọn mẫu máy, RAM, CPU, dung lượng và độ phân giải. PC 8 GB RAM nên bắt đầu 1 máy 2 GB RAM.</li>
<li>Bấm bật máy, lần đầu khởi động lâu hơn các lần sau. Máy mới có CH Play thật, đăng nhập tài khoản Google trong máy.</li>
<li>Gõ phím PC trực tiếp vào máy nhờ bàn phím cứng mặc định.</li></ol>
<h2>4. Cài ứng dụng APK / XAPK</h2>
<p>Chọn máy đang chạy, bấm Cài APK, chọn file .apk hoặc .xapk trên PC. Chờ app báo cài xong rồi mở ứng dụng trong máy Android.</p>
<h2>5. Đặt proxy riêng cho máy</h2>
<p>Mở chi tiết máy, mục proxy: nhập địa chỉ, cổng, tài khoản và mật khẩu proxy HTTP, bấm kiểm tra trước khi lưu. SOCKS5 chưa hỗ trợ trực tiếp.</p>
<h2>6. Đặt GPS tùy chỉnh</h2>
<p>Mở chi tiết máy, nhập vĩ độ và kinh độ, bấm áp dụng khi máy đang chạy. App đọc lại vị trí Android báo về để bạn kiểm chứng.</p>
<h2>7. Snapshot và cập nhật</h2>
<p>Chụp snapshot trước khi thử ứng dụng lạ để khôi phục nhanh. App tự kiểm tra phiên bản mới; khi cập nhật, tải gói mới và làm theo hướng dẫn trong app để giữ dữ liệu máy.</p>
<h2>Xử lý lỗi thường gặp</h2>
<details><summary>Máy không khởi động hoặc đứng ở màn hình chờ</summary><p>Bật ảo hóa VT-x/AMD-V trong BIOS, đóng bớt máy đang chạy, giảm RAM của máy, kiểm tra ổ đĩa còn trống. Khởi động lần đầu có thể mất vài phút trên PC yếu.</p></details>
<details><summary>CH Play không đăng nhập được</summary><p>Chỉ máy tạo mới từ bản 0.4.6 trở đi mới có CH Play thật. Máy cũ tạo từ ảnh cũ cần tạo máy mới. Kiểm tra mạng và proxy của máy.</p></details>
<details><summary>Gõ tiếng Việt không đúng</summary><p>Cập nhật lên v0.4.7 để có bàn phím cứng mặc định, bấm vào ô nhập trong máy Android rồi gõ từ bàn phím PC.</p></details>
<details><summary>Kích hoạt key báo lỗi</summary><p>Kiểm tra mạng, key còn hạn và đúng thiết bị. Key thử đợt hiện tại hết hạn 26/12/2026. Vẫn lỗi thì chụp màn hình báo lỗi gửi qua trang <a href="/lien-he">Báo lỗi &amp; Liên hệ</a>, không gửi mật khẩu.</p></details>
<details><summary>Hết dung lượng ổ đĩa</summary><p>Mỗi máy Android chiếm vài GB. Xóa máy không dùng và snapshot cũ, chuyển thư mục app sang ổ SSD còn trống.</p></details>
""")

page("hoi-dap", "Hỏi đáp", "Câu hỏi thường gặp về MEV EMU: cấu hình chạy mấy máy, key, proxy, GPS, giới hạn máy ảo.",
f"""
<span class="tag">Hỏi đáp</span>
<h1>Câu hỏi thường gặp</h1>
<details><summary>PC của tôi chạy được mấy máy?</summary><p>Phụ thuộc RAM và CPU. PC 8 GB RAM chạy thoải mái 1 máy nhẹ. 16 GB RAM thường chạy 2–4 máy tùy cấu hình từng máy và ứng dụng bên trong. Bắt đầu ít máy rồi tăng dần, theo dõi RAM trống.</p></details>
<details><summary>Tải app có cần key không?</summary><p>Tải miễn phí ở trang <a href="/tai-ve">Tải về</a>. Dùng đầy đủ cần key kích hoạt, liên hệ Zalo 0877 852 153 để nhận key dùng thử giới hạn hoặc báo giá.</p></details>
<details><summary>Đổi máy tính có mất key không?</summary><p>Key gắn thiết bị. Đổi PC hãy liên hệ để chuyển key theo điều kiện đã thỏa thuận khi cấp. Không tự chia sẻ key cho máy khác.</p></details>
<details><summary>Proxy loại nào dùng được?</summary><p>Proxy HTTP có hoặc không tài khoản, đặt riêng từng máy và kiểm tra trước khi chạy. SOCKS5 chưa hỗ trợ trực tiếp.</p></details>
<details><summary>GPS tùy chỉnh có thật không?</summary><p>Có. Nhập tọa độ, áp vào máy đang chạy, app đọc lại vị trí Android báo về khớp tọa độ đã đặt.</p></details>
<details><summary>Có qua được kiểm tra máy ảo như điện thoại thật không?</summary><p>Không hứa điều đó. App có cơ chế giảm dấu hiệu máy ảo ở mức cơ bản, nhưng ứng dụng kiểm tra sâu hoặc chứng thực phần cứng kiểu Play Integrity vẫn có thể nhận ra máy ảo.</p></details>
<details><summary>Danh tính và IMEI đổi trong app có hiện trong Android không?</summary><p>Hồ sơ danh tính lưu trong app. Việc mọi ứng dụng bên trong Android đọc đúng danh tính đó chưa được chứng minh đầy đủ, đừng dùng cho việc cần danh tính phần cứng thật.</p></details>
<details><summary>Dữ liệu máy Android lưu ở đâu?</summary><p>Lưu trên PC của bạn trong thư mục dữ liệu của app. Sao lưu thư mục đó nếu muốn giữ máy và ứng dụng đã cài.</p></details>
<details><summary>Cài được file XAPK không?</summary><p>Được, từ v0.4.4 app cài cả APK và XAPK vào máy đang chạy.</p></details>
<details><summary>Hỗ trợ qua kênh nào?</summary><p>Zalo 0877 852 153 và Facebook Hoàng Nguyễn. Xem trang <a href="/lien-he">Báo lỗi &amp; Liên hệ</a> để gửi đúng thông tin lỗi.</p></details>
""")

page("lien-he", "Báo lỗi & Liên hệ", "Báo lỗi và liên hệ hỗ trợ MEV EMU qua Zalo 0877 852 153 và Facebook Hoàng Nguyễn.",
f"""
<span class="tag">Hỗ trợ</span>
<h1>Báo lỗi &amp; Liên hệ</h1>
<p class="lead">Liên hệ trực tiếp để nhận key, hỗ trợ cài đặt và báo lỗi. Gửi đủ thông tin ngay từ đầu để xử lý nhanh.</p>
<div class="grid">
<div class="card"><h3>Zalo</h3><p><strong>0877 852 153</strong></p><p><a class="btn" href="{ZALO}" target="_blank" rel="noopener">Nhắn Zalo</a></p></div>
<div class="card"><h3>Facebook</h3><p><strong>Hoàng Nguyễn</strong> — facebook.com/hoangdvfb24</p><p><a class="btn" href="{FB}" target="_blank" rel="noopener">Nhắn Facebook</a></p></div>
<div class="card"><h3>Trong app</h3><p>Menu Báo cáo lỗi và Liên hệ có sẵn trong MEV EMU. Nếu gửi trong app không tới, dùng Zalo/Facebook ở trang này.</p></div>
</div>
<h2>Gửi báo lỗi thế nào cho nhanh</h2>
<ul>
<li>Phiên bản MEV EMU (chân app hiện rõ, ví dụ v0.4.7) và phiên bản Windows.</li>
<li>Cấu hình PC: CPU, RAM, ổ đĩa còn trống.</li>
<li>Bạn bấm gì, máy báo gì, lỗi xảy ra lúc nào. Kèm ảnh chụp màn hình lỗi.</li>
<li>Máy Android nào gặp lỗi, cấu hình máy đó, có dùng proxy hay không.</li>
</ul>
<div class="card warn"><strong>Không gửi:</strong> mật khẩu tài khoản, mật khẩu proxy, key đầy đủ hoặc mã xác minh qua tin nhắn báo lỗi. Chỉ cần mô tả lỗi và ảnh chụp màn hình đã che thông tin nhạy cảm.</div>
""")

page("dieu-khoan", "Điều khoản", "Điều khoản sử dụng MEV EMU và key kích hoạt.",
f"""
<span class="tag">Pháp lý</span>
<h1>Điều khoản sử dụng</h1>
<p class="small">Cập nhật 25/12/2026.</p>
<h2>1. Phạm vi</h2>
<p>MEV EMU là phần mềm quản lý tạo điện thoại Android trên PC Windows. Bạn được sử dụng phần mềm theo key đã cấp, trên thiết bị gắn với key, trong thời hạn key còn hiệu lực.</p>
<h2>2. Key kích hoạt</h2>
<ul><li>Key gắn thiết bị, không chia sẻ, không bán lại, không công khai key.</li>
<li>Key dùng thử có thời hạn và có thể bị thu hồi nếu lạm dụng.</li>
<li>Đổi thiết bị, gia hạn, hoàn tiền hoặc đổi key theo điều kiện đã thỏa thuận trực tiếp khi cấp key.</li></ul>
<h2>3. Trách nhiệm người dùng</h2>
<p>Bạn chịu trách nhiệm với tài khoản, nội dung và hoạt động chạy trên máy Android do bạn tạo, tuân thủ pháp luật và điều khoản của các nền tảng bạn sử dụng. Không dùng phần mềm cho hành vi vi phạm pháp luật hoặc xâm phạm quyền của người khác.</p>
<h2>4. Giới hạn bảo đảm</h2>
<p>Phần mềm cung cấp theo hiện trạng. Không bảo đảm máy ảo qua mặt mọi kiểm tra như điện thoại thật, không bảo đảm qua chứng thực phần cứng kiểu Play Integrity, proxy SOCKS5 chưa hỗ trợ trực tiếp, danh tính đặt trong app chưa chứng minh hiện đúng bên trong Android cho mọi ứng dụng. Các giới hạn này ghi rõ ở trang <a href="/tinh-nang">Tính năng</a> trước khi mua.</p>
<h2>5. Dữ liệu</h2>
<p>Dữ liệu máy Android lưu trên PC của bạn. Bạn tự sao lưu. Việc thu thập dữ liệu khi kích hoạt key và báo lỗi ghi ở trang <a href="/quyen-rieng-tu">Quyền riêng tư</a>.</p>
<h2>6. Thay đổi điều khoản</h2>
<p>Điều khoản có thể cập nhật theo phiên bản phần mềm. Bản mới đăng tại trang này kèm ngày cập nhật.</p>
<p>Liên hệ: <a href="{ZALO}" target="_blank" rel="noopener">Zalo 0877 852 153</a> · <a href="{FB}" target="_blank" rel="noopener">Facebook Hoàng Nguyễn</a>.</p>
""")

page("quyen-rieng-tu", "Quyền riêng tư", "Chính sách quyền riêng tư MEV EMU: dữ liệu kích hoạt key, báo lỗi và website.",
f"""
<span class="tag">Pháp lý</span>
<h1>Chính sách quyền riêng tư</h1>
<p class="small">Cập nhật 25/12/2026.</p>
<h2>1. Dữ liệu trên PC của bạn</h2>
<p>Máy Android, ứng dụng đã cài, snapshot, cấu hình proxy và GPS lưu trên PC của bạn. MEV EMU không tải nội dung máy Android của bạn lên máy chủ.</p>
<h2>2. Kích hoạt key</h2>
<p>Khi kích hoạt, app gửi key và mã nhận diện thiết bị tới máy chủ key để kiểm tra hạn và số thiết bị. Máy chủ lưu trạng thái key phục vụ kích hoạt, gia hạn và chống chia sẻ key.</p>
<h2>3. Báo lỗi</h2>
<p>Khi bạn chủ động gửi báo lỗi trong app hoặc qua Zalo/Facebook, thông tin bạn gửi (phiên bản app, mô tả lỗi, ảnh chụp bạn đính kèm) được dùng để xử lý lỗi. Đừng gửi mật khẩu, key đầy đủ hay mã xác minh.</p>
<h2>4. Website mev.ap.vn</h2>
<p>Website giới thiệu sản phẩm, nút tải trỏ tới Google Drive. Website không yêu cầu đăng nhập và không bán dữ liệu người truy cập.</p>
<h2>5. Quyền của bạn</h2>
<p>Muốn hỏi dữ liệu key liên quan tới bạn hoặc yêu cầu xóa thông tin liên hệ đã gửi, nhắn <a href="{ZALO}" target="_blank" rel="noopener">Zalo 0877 852 153</a> hoặc <a href="{FB}" target="_blank" rel="noopener">Facebook Hoàng Nguyễn</a>.</p>
""")

page("phien-ban", "Phiên bản & Trạng thái", "Lịch sử phiên bản MEV EMU và trạng thái máy chủ key.",
f"""
<span class="tag">Phiên bản hiện tại v0.4.7</span>
<h1>Phiên bản &amp; trạng thái máy chủ key</h1>
<div class="card warn"><strong>Trạng thái máy chủ key:</strong> đang bảo trì sửa lỗi phía máy chủ. Nếu kích hoạt key báo lỗi máy chủ, liên hệ <a href="{ZALO}" target="_blank" rel="noopener">Zalo 0877 852 153</a> để được hỗ trợ và gia hạn thời gian dùng thử bị ảnh hưởng. Key thử đợt hiện tại hết hạn 26/12/2026.</div>
<h2>Lịch sử phiên bản</h2>
<table>
<tr><th>Phiên bản</th><th>Thay đổi chính</th></tr>
<tr><td><strong>0.4.7</strong></td><td>Bàn phím cứng mặc định cho máy mới và máy đã tạo, gõ từ bàn phím PC vào Android.</td></tr>
<tr><td>0.4.6</td><td>Máy tạo mới dùng ảnh hệ thống có CH Play thật, mở CH Play đăng nhập được.</td></tr>
<tr><td>0.4.4</td><td>Cài được file XAPK bên cạnh APK.</td></tr>
<tr><td>0.4.3</td><td>Menu Báo cáo lỗi và Liên hệ trong app.</td></tr>
<tr><td>0.4.2</td><td>Tự kiểm tra cập nhật qua mev.ap.vn.</td></tr>
<tr><td>0.4.0</td><td>Giao diện bảng điều khiển mới, thẻ máy và panel chi tiết, GPS tùy chỉnh kiểm chứng trong Android.</td></tr>
<tr><td>0.3.x</td><td>Kích hoạt key dùng thử, trạng thái key và số ngày còn lại hiện đúng trong app.</td></tr>
<tr><td>0.2</td><td>Tạo máy theo cấu hình, sửa thông số, proxy riêng từng máy, hồ sơ danh tính thiết bị.</td></tr>
</table>
<p><a class="btn" href="/tai-ve">Tải bản mới nhất</a></p>
<p class="small">App tự kiểm tra phiên bản mới qua file cập nhật trên trang này. Trang này là bản người đọc của cùng thông tin phiên bản.</p>
""")

# sitemap + robots
urls = ["/", "/tinh-nang", "/tai-ve", "/gia-key", "/huong-dan", "/hoi-dap", "/lien-he", "/dieu-khoan", "/quyen-rieng-tu", "/phien-ban"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"  <url><loc>https://mev.ap.vn{u}</loc></url>\n"
sm += "</urlset>\n"
(ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://mev.ap.vn/sitemap.xml\n", encoding="utf-8")
print("done")
