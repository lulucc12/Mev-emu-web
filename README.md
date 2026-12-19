# MEV EMU — web giới thiệu (mev.ap.vn)

Trang tĩnh một file `index.html`: giới thiệu 12 tính năng, nút **Tải về** trỏ Google Drive, liên hệ Facebook Hoàng Nguyễn. Không giá, không bán lẻ.
Máy chủ key của app chạy riêng trên hosting cũ, không nằm trong kho này.

## Trước khi đẩy lên
- Thay `THAY_LINK_DRIVE_TAI_DAY` trong `index.html` bằng link Google Drive thật của file cài đặt (một chỗ duy nhất).

## Đưa lên Vercel
1. Đẩy thư mục này lên kho GitHub `mev-emu-web` (nhánh `main`).
2. Vercel → Add New Project → Import kho `mev-emu-web` → Framework Preset: Other → Deploy (không cần lệnh build).
3. Project → Settings → Domains → thêm `mev.ap.vn`.
4. Vercel hiện bản ghi DNS cần tạo — chép đúng giá trị trên màn hình đó (mỗi project có thể khác nhau). Lưu ý `mev.ap.vn` là tên dưới đuôi `.ap.vn`, thường Vercel yêu cầu bản ghi CNAME cho host `mev`, không phải A record ở `@`.
5. Tạo bản ghi đó ở nơi quản lý DNS của tên miền, chờ Vercel báo Valid Configuration, mở https://mev.ap.vn kiểm tra nút Tải về.
