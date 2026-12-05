# CH-ERA-ACCURACY trên ảnh concept M1a (2026-12-05)

Phạm vi: 29 ảnh trong `design/concept/m1a/` (sinh bằng Solo Engineer từ prompt đã qua cổng, 27 asset OK + ASSET-002, 003) + `design/concept/scenes-v2/upgraded_v2.png`. Agent `cultural-historian` mở xem cả 29 ảnh; ảnh sửa lại và `upgraded_v2.png` do người viết tự xem (chưa có lần agent thứ hai).

## Verdict: CONCERNS → 3 ảnh đã sinh lại; NOT ASSESSED còn lại
Không REJECT: đúng nơi, đúng thời, không lẫn Trung/Nhật. Không chữ, logo, watermark; không đầu đao, mái tôn, nhà ống, LED, monobloc, smartphone, xe, koi, pagoda; tiền không mệnh giá, chân dung, chữ "đồng", sao, polymer.

| Ảnh | Gate lần 1 | Xử lý |
|---|---|---|
| ui_icon_nhom_caycoi | CONCERNS: khung tre như torii, nhà tranh nền, lá tim gợi bồ đề | **Sinh lại**: cây ổi lá bầu dục + giàn tre chữ A, nền trơn, negative thêm "no torii, no thatched house". Tự xem: đạt |
| ui_the_ruongmau | CONCERNS nhẹ: nhà mái tranh nền | **Sinh lại**: ngô và khoai lang, nền trơn, không nhà. Tự xem: đạt |
| ui_icon_tien | CONCERNS: góc hồi văn và mây "như ý" gợi Trung Hoa | **Sinh lại**: viền lưới in, bông lúa và lá tre, không hồi văn. Tự xem: đạt. Lưu ý: lá tre ở giữa cạnh trên/dưới hơi giống lá cần sa; **chủ dự án/art-director xem** có đổi sang lá khác không |
| 26 ảnh còn lại | OK | Giữ. Ghi chú nhỏ: `env_nhabagian_vang_lv1` hai đầu nóc hơi vểnh (nên thẳng); `env_odat_trong_01` ra thêm nhà nhỏ, tường và chum (spec chỉ yêu cầu ô trống), dấu "+" là thập tự dày; `npc_suu` quai nón là dây thừng (`[unsourced]`); `pet_ca`, `pet_ga` hơi thực so với phong cách đồ chơi (lỗi phong cách, không phải thời đại) |
| upgraded_v2.png | (không qua gate) | Sửu đứng hai chân, áo cánh nâu, quần sẫm, nón lá, liềm: đúng MB §2 Vật nuôi/Cư dân. Vẫn chứa máy tuốt đạp chân (NOT ASSESSED) và có thể có chi tiết khác chưa kiểm; **chưa dùng trong demo hay artifact** |

## NOT ASSESSED (không đổi)
Hàng rào tre, tường rào gạch, trụ cổng có mũ, cổng tre (MB `[unsourced]`; `refs_open/ref_04` không cho cổng ngõ) · màu áo cánh 199x (nâu, chàm của Sửu, Hợi chỉ khớp art bible §5). 27 asset NOT ASSESSED ở cổng prompt (nông cụ, ao, chuồng gà, lũy tre, sơ mi 90, cổng ngõ...) **chưa sinh ảnh**.

## Điều kiện
Ảnh concept chỉ để tham khảo nội bộ; chưa được ship hay đăng. Chạy lại cổng trên ảnh mới nếu sinh lại bất kỳ ảnh nào.
