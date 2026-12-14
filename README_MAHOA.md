# Bucket mã hoá NovelBook_Extend_MaHoa

Bucket này chứa bản **mã hoá toàn bộ** của bucket `uri410/NovelBook_Extend`
(237 file gốc). Bucket gốc không bị thay đổi. Tên file đích = tên gốc + hậu tố `.mahoa.txt`, xếp vào 4 folder trong
`Extensions/`: `truyenchu/` (extension truyện chữ), `truyentranh/` (extension
truyện tranh), `engineTTS/` (model/engine TTS), `moduleext/` (module bổ trợ).
Riêng bucket mã hoá này dùng cấu trúc 4 folder; bucket gốc giữ cấu trúc cũ,
đường dẫn gốc của từng file ghi ở `source_path` trong `manifest.json`, nội dung là
chuỗi mã ASCII theo **bảng mã hoá NovelBook** của Young (bản đã sửa: chữ
hoa/thường, chữ số, dấu câu, tiếng Việt có dấu hoa/thường, dấu cách = `1`,
xuống dòng = `0`, tab = `4`). Mọi mã trong bảng không trùng nhau và không mã
nào là tiền tố của mã khác nên giải mã ngược là duy nhất.

## Cách 1 — "text" (file text thuần: .json, .keep, ...)

Áp dụng khi file giải mã được thành UTF-8, chuẩn hoá NFC không làm thay đổi
nội dung và mọi ký tự đều có trong bảng. Mã hoá: thay từng ký tự bằng mã của
nó trong bảng, nối liền nhau. Giải mã: đọc chuỗi mã theo cây tiền tố (trie)
của bảng — tại mỗi điểm, mã hoàn chỉnh đầu tiên khớp sẽ cho ký tự gốc.

## Cách 2 — "bytes" (file binary: .zip, model TTS, ảnh, text có ký tự ngoài bảng)

Coi file gốc là dòng bit (mỗi byte lấy bit từ cao xuống thấp). Chia dòng bit
thành các nhóm 5 bit; mỗi nhóm là một số 0–31, ánh xạ tới 1 ký tự trong bảng
32 dấu câu/ký hiệu theo đúng thứ tự:
`! " # $ % & ' ( ) * + , - . / : ; < = > ? @ [ \ ] ^ _ ` { | } ~`
rồi mã hoá ký tự đó theo bảng (mỗi mã dài 2 ký tự). Nhóm cuối được đệm bit 0;
số bit đệm (`pad_bits`, 0–4) ghi trong `manifest.json` để cắt bỏ khi giải mã.
Giải mã: giải mã từng cặp ký tự về ký tự dấu câu, map ngược về số 5-bit, ghép
lại thành dòng bit, bỏ `pad_bits` bit cuối, chia 8 bit thành byte.

## Kiểm chứng

Từng file đều được **giải mã vòng tròn** ngay sau khi mã hoá và so SHA-256
với file gốc trước khi upload; chỉ file khớp 100% mới được upload.
`manifest.json` (file thuần, cùng thư mục gốc) liệt kê từng file: đường dẫn
gốc, đường dẫn mã hoá, cách mã hoá (`method`), kích thước gốc/mã hoá,
`sha256` của file gốc và `pad_bits` (nếu có).
