## Render video name
(build_module.py tự thêm " Watch" sau --name, nên name = "Dart Media". Thông tin kênh + tagline từng chương: channel_infomation.json)
1. python3 working-space/tools/render/module/build_module.py intro --name "Dart Media" --tagline "Dòng 1|Dòng 2"   (mỗi short một tagline, xem channel_infomation.json)

2. python3 working-space/tools/render/module/build_module.py outtro --name "Dart Media"

## Avatar và ảnh bìa kênh (channel/)
Trang vẽ: tools/render/module/brand.html (cùng giấy, mực, font như video). Render tĩnh bằng lemo-opuscar (cần thư mục có index.html + assets/PatrickHand.ttf):
1. node core/render/still.mjs <thư mục> 0 --q 'mode=avatar' --size 800x800 --out <out> --prefix avatar_
2. node core/render/still.mjs <thư mục> 0 --q 'mode=banner' --size 2560x1440 --out <out> --prefix banner_
Đổi jpg sang png bằng sips. Ra: channel/avatar.png (800×800), channel/banner.png (2560×1440, chữ nằm gọn vùng an toàn 1546×423 ở giữa).
