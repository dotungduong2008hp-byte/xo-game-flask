# Game XO (Caro) 20x20 bằng Python Flask

Bài tập lớn môn Nhập môn tin học và lập trình - Học viện Công nghệ Bưu chính Viễn thông (PTIT)

- Sinh viên: Đỗ Tùng Dương - Mã sinh viên: B26DCTN031 - Lớp: T26CQKH01-B
- Giảng viên hướng dẫn: Nguyễn Quang Huy
## Giới thiệu
Game XO cho hai người chơi trên bàn cờ 20x20, xếp được 4 ký hiệu liên tiếp
(ngang, dọc hoặc chéo) trước thì thắng.

## Công nghệ
Python 3, Flask (máy chủ và logic game), HTML/CSS/JavaScript (giao diện).

## Cấu trúc thư mục
    xo-game-flask/
    ├── app.py
    ├── templates/
    │   └── index.html
    └── README.md

## Cách chạy
    python -m venv venv
    venv\Scripts\activate
    pip install flask
    python app.py

Mở trình duyệt tại http://127.0.0.1:5000

## Chức năng
- Hiển thị bàn cờ 20x20, đổi lượt X và O
- Chặn đánh vào ô đã có quân
- Phát hiện thắng (ngang, dọc, chéo) và hòa
- Nút "Chơi lại"
