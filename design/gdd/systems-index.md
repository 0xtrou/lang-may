# Systems Index: Làng Mây

> **Status**: Draft (chủ dự án duyệt danh sách và phụ thuộc 2026-12-05)
> **Created**: 2026-12-05
> **Last Updated**: 2026-12-05 (design-review M1: xem `design/reviews/`)
> **Source Concept**: design/game-brief.md; design/narrative/story-bible.md §7; design/concept/layout-plan.md
> **Roadmap, checklist và checkpoint từng milestone:** `production/roadmap.md`. **Nhật ký quyết định:** `production/decisions.md`.
> **Gates:** TD-SYSTEM-BOUNDARY, PR-SCOPE, CD-SYSTEMS: skipped — solo mode.

---

## Overview

Làng Mây là game idle xây nhà trong một xóm realtime.
- **Vòng chơi chính** (brief): ruộng và công trình tự làm ra tiền và exp; người chơi thu hoạch, lên cấp, chọn 1 trong 3 thẻ, mở ô và dựng công trình trên 12 ô cố định của lô mình.
- **Lớp xã hội**: đi bộ trong xóm, thăm nhà người chơi khác, giúp nhau, gom độ thân thiết "tình làng nghĩa xóm".
- **Lớp lịch**: đồng hồ, thời tiết, cúp điện và âm lịch dùng chung cho cả xóm; trên đó chạy các sự kiện xóm, lao động chung (đổi công, hộ đê, công ích) và lễ hội Bắc Bộ.

Các hệ thống dễ vỡ nhất là phần server: tài khoản, lưu trữ, đồng hồ xóm và mạng realtime. Mạng realtime đang chờ ADR backend. Vì vậy MVP tách làm hai mốc:
- **M1:** chơi một mình, để kiểm "mở khoá có vui không".
- **M2:** xóm realtime.

Tên hệ thống ở đây là tên làm việc. Tên khẩu hiệu thời 90 (VAC, Đổi công, Loa xã…) chỉ là gợi ý, chưa khoá: xem `design/research/village-events-1990s.md`.

---

## Systems Enumeration

| # | System Name | Category | Priority | Status | Design Doc | Depends On |
|---|-------------|----------|----------|--------|------------|------------|
| 1 | Tài khoản (đăng nhập) và lưu trữ server (inferred) | Persistence | MVP (M2; M1 lưu cục bộ) | Not Started | — | — |
| 2 | Lô nhà và ô đất (12 ô, điểm đặt trang trí) | Core | MVP (M1) | Approved | design/gdd/lo-nha-va-o-dat.md | — |
| 2b | Nâng cấp nhà ba gian (3 cấp, D-013; mở điểm đặt theo cấp, D-014) | Progression | MVP (M1) | Approved | design/gdd/nang-cap-nha.md | Lô nhà, Tiền và exp, Cấp và mở ô |
| 3 | Danh mục công trình và vật phẩm (nhóm, cấp nâng cấp) | Economy | MVP (M1) | Approved | design/gdd/danh-muc-cong-trinh.md | — |
| 4 | Đồng hồ, thời tiết, âm lịch của xóm (inferred) | Core | MVP (M1 ngày–đêm cục bộ; M2 server) | Not Started | — | — |
| 5 | Bản địa hoá VI/EN (inferred) | Meta | MVP (M1: bảng chuỗi) | Not Started | — | — |
| 6 | Camera sa bàn | Core | MVP (M1) | Not Started | — | Lô nhà |
| 7 | Nhân vật người chơi và joystick | Core | MVP (M1) | Not Started | — | Camera |
| 8 | Tiền và exp | Economy | MVP (M1) | Approved | design/gdd/tien-va-exp.md | Tài khoản (M2) |
| 9 | Sản xuất idle (ruộng, công trình) | Gameplay | MVP (M1) | Approved | design/gdd/san-xuat-idle.md | Lô nhà, Danh mục, Tiền và exp, Đồng hồ |
| 10 | Cấp và mở ô | Progression | MVP (M1) | Approved | design/gdd/cap-va-mo-o.md | Tiền và exp, Lô nhà |
| 11 | Mạng realtime trong xóm | Core | MVP (M2) | Not Started (chặn: ADR backend) | — | Tài khoản, Nhân vật |
| 12 | Thẻ chọn 1 trong 3 | Progression | MVP (M1) | Approved | design/gdd/the-chon-1-trong-3.md | Cấp và mở ô, Danh mục |
| 13 | Thu nhập khi vắng mặt | Economy | MVP (M1) | Approved | design/gdd/thu-nhap-vang-mat.md | Sản xuất idle, Đồng hồ |
| 14 | NPC con giáp (4 con: Sửu, Thân, Hợi, Tuất; D-009) | Gameplay | MVP (M1) | Not Started | — | Danh mục, Lô nhà |
| 15 | Thăm nhà, emote, nhà vắng chủ | Gameplay | MVP (M2) | Not Started | — | Mạng realtime, Lô nhà |
| 16 | Tình làng nghĩa xóm (thân thiết) | Progression | Vertical Slice | Not Started | — | Tài khoản, NPC, Thăm nhà |
| 17 | Nhờ việc, việc vặt | Gameplay | Vertical Slice | Not Started | — | NPC, Tình làng nghĩa xóm |
| 18 | Sự kiện xóm (cúp điện, mưa cào thóc, phơi thóc, karaoke) | Gameplay | Vertical Slice (cúp điện, mưa); Alpha (phần còn lại) | Not Started | — | Đồng hồ, Mạng realtime, Tình làng nghĩa xóm |
| 19 | Lao động chung: đổi công, hộ đê mùa lũ, mười ngày công ích | Gameplay | Alpha | Not Started | — | Sự kiện xóm, Tình làng nghĩa xóm |
| 20 | Lịch lễ Bắc Bộ và treo cờ | Narrative | Alpha | Not Started | — | Đồng hồ, Sự kiện xóm |
| 21 | Hội thi trâu khoẻ, trâu đẹp | Gameplay | Full Vision | Not Started | — | Lịch lễ, Danh mục |
| 22 | Cửa hàng đồ trang trí | Economy | MVP (M2, bản tạm) | Not Started | — | Tiền và exp, Lô nhà |
| 22b | Kho đồ trang trí nhà (vật đã mua, lắp vào điểm đặt theo cấp nhà; D-016) | Economy | MVP (M2, đi cùng #22) | Not Started | — | Cửa hàng, Lô nhà, Nâng cấp nhà |
| 23 | Tủ đồ nhân vật và bảng tên | Gameplay | Vertical Slice (bảng tên cơ bản: M2) | Not Started | — | Tài khoản, Nhân vật |
| 24 | Chợ phiên | Economy | Alpha | Not Started | — | Tiền và exp, Sản xuất idle |
| 25 | Thoại NPC và onboarding (E0 ở M1, E0b ở M2) | Narrative | MVP | Not Started | — | NPC |
| 26 | Kho truyện của Thìn | Narrative | Alpha | Not Started | — | Thoại NPC, Sự kiện xóm |
| 27 | Mua thêm lô | Economy | Full Vision | Not Started | — | Lô nhà, Tiền và exp, Mạng realtime |
| 28 | Kiếm tiền (IAP bán thẳng, vé mùa, quảng cáo thưởng) | Economy | Full Vision | Not Started | — | Cửa hàng, Tài khoản |
| 29 | HUD mỏng và menu | UI | MVP (M1) | Not Started | — | Các hệ thống gameplay |
| 30 | Loa xã (thông báo) | UI | Vertical Slice | Not Started | — | Đồng hồ, Sự kiện xóm |
| 31 | Màn "trong lúc bạn đi vắng" | UI | MVP (M1) | Not Started | — | Thu nhập khi vắng mặt |
| 32 | Âm thanh môi trường và nhạc (inferred) | Audio | Vertical Slice | Not Started | — | Đồng hồ, Sự kiện xóm |
| 33 | Analytics (inferred) | Meta | Vertical Slice (sự kiện tối thiểu: M1) | Not Started | — | Tài khoản |

---

## Categories
Dùng các nhóm: Core, Gameplay, Progression, Economy, Persistence, UI, Audio, Narrative, Meta. Định nghĩa theo `.claude/docs/templates/systems-index.md`.

---

## Priority Tiers

| Tier | Definition | Target Milestone | Design Urgency |
|------|------------|------------------|----------------|
| **MVP** | Vòng chơi chính chạy được. Tách thành M1 (một mình) và M2 (xóm realtime) | M1, M2 trong `production/roadmap.md` | Design FIRST |
| **Vertical Slice** | Một xóm "sống" trọn vẹn đúng chủ đề "nhà là nơi có hàng xóm" | M3 | Design SECOND |
| **Alpha** | Đủ một năm làng: lao động chung, lễ hội, chợ, kho truyện | M4 | Design THIRD |
| **Full Vision** | Hội thi trâu, mua lô, kiếm tiền | M5 | Design as needed |

---

## Dependency Map

### Foundation Layer (no dependencies)
1. Tài khoản và lưu trữ: mọi tiến trình, thăm nhà, thân thiết đều ghi vào đây.
2. Lô nhà và ô đất: khuôn cố định, không bao giờ đổi layout (layout-plan).
3. Danh mục công trình và vật phẩm: dữ liệu cho sản xuất, thẻ, NPC, cửa hàng.
4. Đồng hồ, thời tiết, âm lịch: nhịp chung cho sự kiện, lễ, thu nhập vắng mặt.
5. Bản địa hoá: chuỗi VI/EN từ ngày đầu, vì đã chọn thị trường quốc tế.

### Core Layer
1. Camera sa bàn: phụ thuộc Lô nhà.
2. Nhân vật và joystick: phụ thuộc Camera.
3. Tiền và exp: phụ thuộc Tài khoản.
4. Sản xuất idle: phụ thuộc Lô nhà, Danh mục, Tiền và exp, Đồng hồ.
5. Cấp và mở ô: phụ thuộc Tiền và exp, Lô nhà.
6. Mạng realtime: phụ thuộc Tài khoản, Nhân vật. **Chặn bởi ADR-0001.**

### Feature Layer
Gồm #12–#28 trong bảng trên, mỗi hệ thống phụ thuộc như cột "Depends On". Không có vòng phụ thuộc: Nhờ việc chỉ ghi điểm vào Tình làng nghĩa xóm, không đọc ngược lại để mở việc.

### Presentation Layer
HUD và menu, Loa xã, Màn vắng mặt, Âm thanh.

### Polish Layer
Analytics.

---

## Recommended Design Order

| Order | System | Priority | Layer | Agent(s) | Est. Effort |
|-------|--------|----------|-------|----------|-------------|
| 1 | Lô nhà và ô đất | MVP M1 | Foundation | game-designer, level-designer | S |
| 2 | Danh mục công trình và vật phẩm | MVP M1 | Foundation | systems-designer, economy-designer | M |
| 3 | Tiền và exp | MVP M1 | Core | economy-designer | M |
| 4 | Sản xuất idle | MVP M1 | Core | systems-designer | M |
| 5 | Cấp và mở ô | MVP M1 | Core | systems-designer | S |
| 6 | Thẻ chọn 1 trong 3 | MVP M1 | Feature | game-designer | S |
| 7 | Đồng hồ (ngày–đêm cục bộ) | MVP M1 | Foundation | systems-designer | S |
| 8 | Thu nhập khi vắng mặt và màn vắng mặt | MVP M1 | Feature | economy-designer, ux-designer | S |
| 9 | Camera sa bàn, nhân vật và joystick | MVP M1 | Core | game-designer, ux-designer | M |
| 10 | NPC con giáp (4 con), thoại và onboarding E0 | MVP M1 | Feature | game-designer, writer | M |
| 11 | HUD mỏng và menu | MVP M1 | Presentation | ux-designer | S |
| 12 | Bản địa hoá (bảng chuỗi) | MVP M1 | Foundation | localization-lead | S |
| 13 | Tài khoản và lưu trữ server | MVP M2 | Foundation | technical-director, security-engineer | L |
| 14 | Mạng realtime trong xóm | MVP M2 | Core | network-programmer | L |
| 15 | Thăm nhà, emote, nhà vắng chủ; onboarding E0b | MVP M2 | Feature | game-designer, network-programmer | M |
| 16 | Cửa hàng đồ trang trí (bản tạm), bảng tên | MVP M2 | Feature | economy-designer | S |
| 17–23 | Tình làng nghĩa xóm, Nhờ việc, Sự kiện xóm, Loa xã, Âm thanh, Tủ đồ, Analytics | Vertical Slice | Feature, Presentation | xem roadmap M3 | M–L |
| 24–27 | Lao động chung, Lịch lễ, Chợ phiên, Kho truyện | Alpha | Feature | xem roadmap M4 | M–L |
| 28–30 | Hội thi trâu, Mua thêm lô, Kiếm tiền | Full Vision | Feature | xem roadmap M5 | M–L |

---

## High-Risk Systems

| System | Risk | Mitigation |
|--------|------|-----------|
| Mạng realtime | Backend chưa chọn; chi phí server; số người mỗi xóm chưa chốt | ADR-0001 trước M2; M1 không phụ thuộc mạng |
| Tài khoản và lưu trữ | Đăng nhập ngay (`owner`) làm tăng phạm vi MVP; lưu trữ chống gian lận | ADR-0002, ADR-0004; M1 lưu cục bộ, có đường chuyển dữ liệu |
| Đồng hồ xóm | Mọi sự kiện, lễ và thu nhập vắng mặt phụ thuộc vào nó; lệch giờ giữa máy và server | Server là nguồn duy nhất từ M2 |
| Sự kiện, lễ hội | Nhạy cảm văn hoá (cờ, đình, hộ đê, pháo) | Cổng CH-ERA-ACCURACY cho mọi nội dung sự kiện |

---

## Progress Tracker

| Metric | Count |
|--------|-------|
| Total systems identified | 35 |
| Design docs started | 8 |
| Design docs reviewed | 8 |
| Design docs approved | 8 |
| MVP systems designed | 8/20 (cả 8 Approved) |
| Vertical Slice systems designed | 0/7 |

---

## Next Steps
- [ ] `/design-system lo-nha-va-o-dat`: thiết kế hệ thống đầu tiên trong design order.
- [ ] `/architecture-decision`: ADR-0001 backend realtime (hỏi chủ dự án trước, theo CLAUDE.md).
- [ ] `/design-review` cho từng GDD xong.
