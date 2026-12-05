# Nước ruộng: cơ chế vật lý và cách làm (tham khảo)

> Chủ dự án 2026-12-05: "nước thì đang làm sai rồi, tìm cơ chế vật lý của nước qua các dự án trên mạng và lưu lại rồi gửi agent nhé".
> Tài liệu này dùng để học kỹ thuật. Không chép shader, texture hay asset trả phí nào vào repo. Muốn thêm package hoặc asset shader thì phải hỏi chủ dự án (CLAUDE.md, quy tắc 4).

## 0. Vì sao bản hiện tại sai

Bản hiện tại là một hộp mỏng màu ngọc, alpha khoảng 0,6–0,75, có thêm vòng và vệt trắng dựng bằng hình học. Kết quả là mặt nước đục, che mất bùn, trông như tấm nhựa.

Nhìn theo vật lý thì camera diorama nghiêng khoảng 45°. Theo Fresnel (§1.2), ở góc này nước **gần như trong suốt**: chỉ khoảng 2–3% ánh sáng bị phản xạ, còn lại đi xuyên xuống đáy. Vì vậy người xem phải thấy **bùn nâu và sỏi** ở đáy, chỉ ngả ngọc nhẹ, và chỗ sâu thì đậm hơn. Vệt trắng chỉ xuất hiện ở bọt sóng mạnh hoặc chỗ phản chiếu mặt trời. Ruộng nước lặng thì không có cả hai thứ đó.

## 1. Cơ chế vật lý (dùng cho cả shader lẫn khi dựng mô hình)

### 1.1 Hấp thụ theo độ sâu (Beer–Lambert)

- Công thức: `T(d) = exp(-σ · d)`, tính riêng cho từng kênh màu.
- Nước hấp thụ đỏ nhanh nhất, rồi đến lục, chậm nhất là lam.
- Hệ quả:
  - Chỗ nông nhìn rõ đáy, màu gần như giữ nguyên.
  - Chỗ sâu ngả xanh ngọc rồi xanh lam đậm.
- Trong game, thay công thức bằng một gradient tô theo độ sâu: nông thì gần như không màu, sâu thì xanh ngọc đậm.
  - Độ sâu lấy từ hiệu giữa scene depth và độ sâu của mặt nước.
  - Nguồn: Ameye; z4gon; Godot «Absorption Based Stylized Water».
- **Ruộng lúa của mình:** sâu chỉ 3–8 cm, nên gần như toàn bộ mặt ruộng là vùng nông. Màu ngọc chỉ là một lớp phủ nhẹ lên bùn nâu.

### 1.2 Phản xạ theo góc nhìn (Fresnel, xấp xỉ Schlick)

- Công thức: `R = R0 + (1 − R0)(1 − cosθ)^5`, với R0 của nước ≈ 0,02.
- Phản xạ theo góc nhìn:

  | Góc nhìn | Phần ánh sáng phản xạ |
  |---|---|
  | Nhìn thẳng từ trên xuống | ≈ 2% |
  | Nghiêng 45° | ≈ 2–3% |
  | Gần sát mặt nước | lên tới 100% |

- **Ruộng lúa của mình:** phản chiếu trời chỉ là một lớp tint xanh trời rất nhẹ, mạnh dần ở phía xa camera. Không có mảng trắng lớn.

### 1.3 Khúc xạ (Snell, n ≈ 1,33)

- Đáy trông nông hơn thực tế, khoảng ¾ độ sâu thật.
- Khi mặt nước gợn, hình ảnh đáy hơi méo theo gợn.
- Trong shader: lấy mẫu ảnh phía sau nước (URP Opaque Texture, node Scene Color), lệch UV theo normal của gợn sóng.
- Nguồn: Ameye; z4gon; Minions Art.

### 1.4 Đường tiếp giáp (intersection / shoreline foam)

- Chỗ mặt nước chạm vật thể (bờ, gốc khóm lúa) có một đường sáng mảnh.
- Cách làm: so độ sâu cảnh với độ sâu mặt nước; hiệu nhỏ hơn ngưỡng thì vẽ một vệt sáng, có cắt bằng noise.
- Nguồn: Roystan/IronWarrior ToonWaterShader (ngưỡng cắt noise thay đổi theo độ sâu); bản port Godot; Babylon.
- Blog nature shaders của Unity lưu ý: suối kiểu Ghibli chỉ có **bọt rất mảnh** sát bờ.
- **Ruộng lúa của mình:** nước lặng, nên đường tiếp giáp mảnh (1–2 cm), màu kem ấm, không trắng tinh. Bờ đá gần nước có thể đậm hơn một chút (ướt).

### 1.5 Gợn mao dẫn (ripple)

- Gió nhẹ làm mặt nước có gợn nhỏ.
- Quanh thân cây có vòng gợn đồng tâm, tắt dần theo khoảng cách.
- Trong shader: hai normal map nhỏ cuộn ngược chiều nhau, cộng thêm một texture vòng tròn tại vị trí từng khóm (hoặc decal).
- Gợn chỉ làm **méo phản chiếu và khúc xạ**. Nó không tự có màu trắng.

### 1.6 Caustics (vân sáng dưới đáy)

- Nước nông dưới nắng sẽ có lưới vân sáng di chuyển dưới đáy.
- Cách làm: chiếu một texture caustics lên đáy, cuộn hai lớp, nhân theo hướng nắng.
- Nguồn: martinRenou threejs-caustics; Godot «Water with Caustics»; gói Stylized Water for URP của Ameye có tính năng này.
- **Ruộng lúa của mình:** tuỳ chọn, cường độ thấp, dành cho lv3 hoặc chế độ chất lượng cao. Theo ADR-0003 thì phải đo hiệu năng trước khi bật.

### 1.7 Ánh nắng lấp lánh (specular glint)

- Đốm sáng nhỏ, sắc, nằm ở hướng phản chiếu mặt trời qua các gợn.
- Mỗi lần nhìn chỉ vài đốm. Đây là **chỗ duy nhất** được phép có màu gần trắng.

## 2. Chia việc: mô hình Forma và shader URP

| Hạng mục | Mô hình Forma (`kit_mat_nuoc`, ruộng) | Shader URP (`LM/StylizedWater`, sau này) |
|---|---|---|
| Đáy bùn | **Hình học thật**: mặt bùn nhấp nhô nhẹ, sỏi nhỏ 1–3 cm, màu bùn `#7A5236`–`#8C6040`, ướt nên tối hơn đất bờ | — |
| Hấp thụ | Tô màu đỉnh (vertex colour) lên đáy: giữa ruộng sâu hơn thì tối và ngả ngọc hơn một chút | Gradient theo độ sâu (§1.1) |
| Mặt nước | **Một mặt phẳng duy nhất**, cao hơn bùn 4–6 cm, không có độ dày, không có cạnh trắng | Trong suốt, có Fresnel, khúc xạ |
| Màu mặt nước | Ngọc `#5FB8B0`, alpha **0,15–0,25** (chỉ dùng cho preview) | Do shader tính |
| Phản chiếu | Không dựng hình học | Tint trời theo Fresnel (§1.2) |
| Vòng gợn quanh khóm | Không dựng thành hình học trắng. Nếu cần cho preview: vòng mảnh, cùng màu nước nhưng sáng hơn 10–15%, alpha ≤0,2 | Normal map và texture vòng (§1.5) |
| Đường tiếp giáp bờ | Dải bùn ướt tối hơn sát chân bờ đá | Đường sáng mảnh màu kem (§1.4) |
| Caustics, lấp lánh | Không | Tuỳ chọn (§1.6, §1.7) |

**Thứ tự lớp** (từ dưới lên):

1. Đáy bùn (đục).
2. Sỏi và gốc khóm cắm xuống bùn.
3. Mặt nước trong suốt.
4. Thân lúa, lá nhô lên khỏi mặt nước.

Lúa phải **cắm qua mặt nước xuống bùn**, nghĩa là gốc nằm dưới mặt nước, không đứng trên mặt nước.

Theo ADR-0003 thì alpha-blend bị cấm cho foliage, còn nước được dùng một lớp transparent. Mỗi ruộng chỉ có một mặt nước, nên SetPass tăng thêm 1.

## 3. Preview three.js (để agent kiểm tra trước khi có Unity)

- **Mặt nước:** dùng `MeshPhysicalMaterial` với các thông số sau.
  - `transmission` 0,9, `roughness` 0,05, `ior` 1,33, `thickness` 0,05.
  - `attenuationColor` `#5FB8B0`, `attenuationDistance` khoảng 0,15. Đây chính là Beer–Lambert của three.js.
  - Cần `envMap` trời, ví dụ `RoomEnvironment` hoặc gradient trời, để có Fresnel.
- **Nếu transmission nặng hoặc lỗi:** dùng `MeshStandardMaterial` với `transparent: true`, `opacity` 0,2, `roughness` 0,1, `metalness` 0, cộng env map.
- **Gợn:** gán một normal map noise nhỏ cho mặt nước. Chỉ dùng cho preview; không đưa vào GLB nguồn.
- **Kiểm tra:** chụp ở góc 45°. Phải thấy rõ bùn nâu và sỏi qua nước, nước chỉ ngả ngọc nhẹ, **không có vệt trắng**. Chụp thêm cận cảnh một khóm lúa để thấy gốc chìm dưới nước.

## 4. Tiêu chí duyệt nước

1. Nhìn 45° thấy đáy bùn nâu và sỏi; nước trong, tint ngọc nhẹ.
2. Không có vệt hoặc vòng trắng đục. Chỉ cho phép đường tiếp giáp mảnh màu kem và vài đốm lấp lánh.
3. Gốc lúa chìm dưới mặt nước.
4. Sát bờ đá có bùn ướt tối hơn.
5. So cạnh concept `design/concept/m1a/` cùng khung hình thì người xem phải thấy cùng loại nước.

## 5. Nguồn

| Nguồn | Học gì |
|---|---|
| [Alexander Ameye: Stylized water shader (Shader Graph, URP)](https://alexanderameye.github.io/notes/stylized-water-shader) | Bật Depth và Opaque Texture; màu, alpha, khúc xạ, bọt đều theo độ sâu |
| [Unity blog: Nature shaders with Shader Graph](https://unity.com/blog/engine-platform/nature-shaders-with-shader-graph-in-2022-lts) | Bọt rất mảnh sát bờ kiểu Ghibli |
| [z4gon: Water shader Unity](https://z4gon.github.io/project/water-shader-unity) | Scene Color để khúc xạ; Scene Depth cộng noise để làm bọt |
| [Minions Art: Shader Graph interactive water](https://www.patreon.com/posts/shader-graph-30490169) | Khúc xạ, đường giao, tô màu theo độ sâu (cập nhật cho Unity 6) |
| [80.lv: Tutorial making a stylized water shader in Unity](https://80.lv/articles/tutorial-making-a-stylized-water-shader-in-unity) | Quy trình tổng quát |
| [IronWarrior/ToonWaterShader (Roystan)](https://awesome.ecosyste.ms/projects/github.com%2FIronWarrior%2FToonWaterShader) | Bọt theo depth buffer, ngưỡng cắt noise theo độ sâu |
| [Godot Shaders: Toon Water](https://godotshaders.com/shader/toon-water/) | Bản port bọt theo depth test |
| [Godot Shaders: Absorption Based Stylized Water](https://godotshaders.com/shader/absorption-based-stylized-water/) | Hấp thụ theo độ sâu (Beer–Lambert) |
| [Godot Shaders: Water with Caustics](https://godotshaders.com/shader/water-with-caustics/) | Caustics; tô mượt hoặc toon |
| [martinRenou: Real-time rendering of water caustics](https://medium.com/@martinRenou/real-time-rendering-of-water-caustics-59cda1d74aa) | Caustics thời gian thực (three.js) |
| [three.js forum: Toon water with depth fog and foam](https://discourse.threejs.org/t/toon-water-shader-with-depth-based-fog-and-intersection-foam/35978) | Port toon water sang web, dùng cho preview |
| [three.js forum: depthTexture for toon water](https://discourse.threejs.org/t/how-to-effectively-use-depthtexture-for-water-toon-shader/49773) | Đọc depth texture trong three.js |
| [Envato Tuts+: Creating toon water for the web](https://code.tutsplus.com/creating-toon-water-for-the-web-part-2--cms-30485t) | Bọt và đường giao trên web |
| [Stylized Water for URP (Ameye, Asset Store)](https://marketplace.unity.com/packages/vfx/shaders/stylized-water-1-71207) | Tham khảo danh sách tính năng; **chưa mua hay cài, cần chủ dự án duyệt** |

Shader `LM/StylizedWater` sẽ viết sau bằng Shader Graph, theo §1. Trước khi làm phải có ADR và đo ở scene spike.
