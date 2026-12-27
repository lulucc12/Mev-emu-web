# MEV AI — web hệ sinh thái (mev.ap.vn)

Trang chủ `/` giới thiệu **hệ sinh thái MEV AI** của Hoàng Nguyễn: model AI riêng
**mevaiv3-flash** (API tương thích OpenAI), Media MEV, MEV EMU, Crisis Shield,
nội dung HOANGVPN và các ứng dụng tiện ích.

Các trang phụ dành cho ứng dụng:

- `/ung-dung` — danh sách ứng dụng trong hệ sinh thái
- `/mevaiv3-flash` — model AI riêng, API tương thích OpenAI
- `/media-mev` — ứng dụng trợ lý MEV AI (Android/Windows)
- `/mev-emu` — trình quản lý tạo điện thoại Android trên PC
- `/tinh-nang`, `/tai-ve`, `/gia-key`, `/huong-dan`, `/hoi-dap`, `/lien-he`,
  `/dieu-khoan`, `/quyen-rieng-tu`, `/phien-ban` — trang phụ của MEV EMU

## Dựng lại trang

```bash
python3 build_ecosystem.py   # trang chủ + trang ứng dụng + sitemap
python3 build_pages.py       # các trang phụ MEV EMU
```

Máy chủ key của app MEV EMU chạy riêng trên hosting cũ, không nằm trong kho này.
`version.json` là file app MEV EMU kiểm tra cập nhật — không đổi tên/xóa.

## Đưa lên

Đẩy thư mục này lên kho GitHub `lulucc12/Mev-emu-web` (nhánh `main`); Cloudflare
dự án `mev-emu-web` tự deploy, route `mev.ap.vn/*` trỏ vào dự án.
