# Làng Mây: quy hoạch khu đất (nháp 1, 2026-12-05)

> Mục tiêu: bố cục cố định từ ngày đầu. Thêm nội dung về sau không bao giờ phải dời nhà, sân hay ô đất đã có.

## Lời chủ dự án
- "build sẵn ground có nhà, unlock thêm bằng exp và tiền cho các công trình phụ em nhé."
- "thiếu công trình rồi, em xem plan là có bao nhiêu công trình, khả năng mở rộng thế nao, tránh làm game bị đổi layout nhé"
- "không được cụ thể cây gì con gì nhé, chỉ là khoảnh đất đó, sau đó mới chọn công trình lên đó (máy móc, cây cối, chuồng trại, ...)"

## Bố cục
```
      [ vành ngoài sau lũy tre: dự trữ mở rộng ]
 ┌───────────────────────────────────────────────┐
 │ [L1]        [   NHÀ CHÍNH (cố định)   ]   [R1] │
 │ [L2]        [   SÂN GẠCH (cố định)    ]   [R2] │
 │ [L3]                                      [R3] │
 │ [L4]                 lối vào              [R4] │
 │      [F1]   [F2]       ║       [F3]   [F4]     │
 └───────────────────────────────────────────────┘
              (camera nhìn từ phía dưới)
```
- **12 ô đất cùng kích thước:** L1–L4 bên trái, R1–R4 bên phải, F1–F4 hàng trước. *(provisional: số ô và vị trí)*
- **F1 có sẵn một thửa ruộng lúa** để người chơi thu hoạch ngay từ phút đầu. 11 ô còn lại là đất trống cắm cọc dây.
- Nhà chính, sân gạch, lối vào và lũy tre là phần cố định, không phải ô.

## Luật ô đất
1. **Ô không gắn công trình.** Mở ô bằng cấp (exp) và tiền, rồi chọn công trình đặt lên ô.
2. **Công trình chia theo nhóm** (máy móc, cây cối, chuồng trại, ruộng...). Danh sách cụ thể để `/map-systems` và `/material-bible` quyết, không khoá ở đây.
3. **Mọi công trình vừa đúng một ô.** Không có công trình chiếm hai ô, nên bố cục không bao giờ phải dời.
4. **Mỗi công trình có các cấp nâng cấp** nằm gọn trong ô của nó. *(provisional: 3 cấp)*
5. **Đổi công trình:** người chơi có thể dỡ công trình để đặt thứ khác lên ô. *(guessed, cần quyết)*
6. **Thẻ chọn 1 trong 3** đưa ra lựa chọn công trình khi mở ô hoặc khi lên cấp. *(guessed)*

## Mở rộng không đổi bố cục
- **Nhà chính nâng cấp tại chỗ**, giữ nguyên nền.
- **Đồ trang trí và IAP gắn vào điểm đặt cố định** (hiên, sân, trong nhà, ven lối đi). Đồ mới là mẫu khác cho điểm đặt cũ.
- **Công trình mới trong các bản cập nhật** chỉ là lựa chọn mới cho ô có sẵn.
- **Mở rộng lớn:** mua lô đất trống bên cạnh trong xóm (xem phần xóm thế giới mở bên dưới); lô cũ giữ nguyên.

## Thay đổi 2026-12-05: xóm thế giới mở
### Lời chủ dự án
- "cho anh 1 map khu phố luôn đi, thế giới mở luôn đi em, nhưng chỉ được modify nhà của mình thôi, sau anh muốn cho mua thêm đất, mua nhà ,..."
- Trả lời câu hỏi: nhà khác trong xóm là của **người chơi thật**; di chuyển bằng **điều khiển nhân vật đi bộ**; **realtime trong xóm** (thấy nhau cùng lúc).

### Hệ quả
- Khu đất 12 ô ở trên giờ là **một lô nhà** trong bản đồ xóm. Mọi lô dùng chung khuôn bố cục này, nên lô nào cũng không bao giờ phải đổi layout.
- **Bản đồ xóm cố định:** đường làng, đình, ao, chợ, cổng làng, sân đình là của chung, không ai sửa được. Người chơi chỉ sửa trong lô mình sở hữu.
- **Mua thêm đất, mua nhà (sau):** xóm có sẵn lô trống để bán. Mua lô bên cạnh không làm thay đổi lô đang có.
- **Đổi so với vision:** vision ghi "thăm làng bất đồng bộ"; nay chủ dự án chọn realtime. Cần ADR về backend (chưa chọn dịch vụ; phải hỏi chủ dự án trước khi thêm package hay service). Gói Netcode for GameObjects và Unity Multiplayer Services đã có sẵn trong project.
- **Câu hỏi còn mở:** mỗi xóm bao nhiêu lô và bao nhiêu người cùng lúc; người lạ hay chỉ bạn bè; khi chủ nhà offline thì nhà hiện thế nào; lô trống được bán bằng tiền trong game hay IAP.
