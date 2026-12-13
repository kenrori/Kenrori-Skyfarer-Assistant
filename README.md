# Kenrori Skyfarer Assistant

Userscript hỗ trợ Granblue Fantasy (GBF) cho Brave + Tampermonkey trên PC và các trình duyệt Android có hỗ trợ userscript.

## Trạng thái dự án

**v3.6.0 (nhánh `develop`).** Mã nguồn đã được kiểm tra cú pháp và giao diện ngoại tuyến ở giai đoạn phát triển, **chưa xác nhận toàn bộ tính năng chạy ổn định trong GBF thật**. Không nên coi nhánh `main` là một bản phát hành đã được xác minh.

- Mã nguồn: [`Kenrori-Skyfarer-Assistant.user.js`](./Kenrori-Skyfarer-Assistant.user.js)
- Thay đổi mới nhất: [`docs/v3.6.0-notes.md`](./docs/v3.6.0-notes.md) · trước đó: [`docs/v3.5.0-notes.md`](./docs/v3.5.0-notes.md)
- Đánh giá mã: [`docs/AUDIT-2026-12-13.md`](./docs/AUDIT-2026-12-13.md) · Nguồn ảnh: [`docs/ASSETS.md`](./docs/ASSETS.md)
- Kiểm tra trước mỗi lần cập nhật: `bash tools/check.sh`
- Hướng dẫn cho Claude: [`docs/CLAUDE_HANDOFF.md`](./docs/CLAUDE_HANDOFF.md)

## Trọng tâm

- Một HUD và một bảng Assistant thống nhất; HUD Mini/Gọn/Mở rộng.
- Mục tiêu Weapon/Item EN/JP, hiển thị số lượng ghi nhận và mục tiêu; raid count là phụ.
- Farm/Battle Macro, Quest/Host Raid, Sandbox, Raid Finder, Unite and Fight.
- Boss Academy, Grid, Team, Build Advisor, Farm Planner, Character Progression.
- Không chuyển đổi popup làm mất form, không làm hỏng dữ liệu hoặc trạng thái farm.

## Quy tắc trước khi dùng

Dừng farm, sao lưu cấu hình cũ và kiểm thử trong môi trường riêng trước khi thay bản đang dùng. Đừng chạy hai userscript điều khiển cùng một tab GBF. Kiểm tra nguồn và giấy phép của asset trước khi phát hành công khai.
