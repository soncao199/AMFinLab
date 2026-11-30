# AM Fin Lab

Hệ thống quản trị (admin) cho website tài chính **AM Fin Lab**, viết bằng Python với
[Django](https://www.djangoproject.com/) và giao diện admin [Unfold](https://unfoldadmin.com/).

## Chạy trên máy của bạn (localhost)

Chỉ cần làm **phần 1 và 2 một lần duy nhất**. Những lần sau chỉ cần làm phần 3.

### 1. Cài đặt công cụ (một lần)

- **Python 3.10 trở lên**: tải tại <https://www.python.org/downloads/>.
  Trên Windows, khi cài nhớ tick ô **"Add Python to PATH"**.
- **Git**: tải tại <https://git-scm.com/downloads>.

Kiểm tra bằng cách mở Terminal (macOS) hoặc PowerShell (Windows) và gõ:

```bash
python --version
git --version
```

(Trên macOS nếu `python` không chạy, hãy dùng `python3` ở mọi lệnh bên dưới.)

### 2. Tải code và cài đặt (một lần)

```bash
# Tải code về máy
git clone https://github.com/soncao199/AMFinLab.git
cd AMFinLab

# Tạo "môi trường ảo" để cài thư viện riêng cho dự án
python -m venv .venv
```

Kích hoạt môi trường ảo:

- **macOS / Linux:** `source .venv/bin/activate`
- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
  (nếu bị báo lỗi quyền, chạy trước: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`)

Khi kích hoạt thành công, đầu dòng lệnh sẽ có chữ `(.venv)`. Tiếp tục:

```bash
# Cài thư viện
pip install -r requirements.txt

# Tạo file cấu hình .env từ file mẫu
#   macOS / Linux:
cp .env.example .env
#   Windows:
copy .env.example .env

# Tạo database (file db.sqlite3)
python manage.py migrate

# Tạo tài khoản admin (nhập tên đăng nhập, email, mật khẩu)
python manage.py createsuperuser
```

### 3. Chạy website (mỗi lần muốn dùng)

```bash
cd AMFinLab
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
python manage.py runserver
```

Mở trình duyệt vào **<http://127.0.0.1:8000/admin/>** và đăng nhập bằng tài khoản vừa tạo.
Bấm `Ctrl + C` trong cửa sổ dòng lệnh để tắt server.

**Đổi ngôn ngữ (Tiếng Việt / English):** bấm vào tên tài khoản ở góc dưới bên trái,
rồi chọn 🇻🇳 Tiếng Việt hoặc 🇬🇧 English. Trang mặc định là tiếng Việt và sẽ nhớ lựa chọn của bạn.

### Cập nhật code mới

Khi có code mới trên GitHub:

```bash
git pull
pip install -r requirements.txt
python manage.py migrate
```

## Cấu trúc thư mục

```
amfinlab/
├── config/            # Cấu hình chung của Django (settings, urls)
├── templates/         # Giao diện HTML tùy chỉnh (sẽ dùng sau)
├── locale/            # Bản dịch Việt / Anh cho phần tự viết (sẽ dùng sau)
├── manage.py          # Công cụ dòng lệnh của Django
├── requirements.txt   # Danh sách thư viện cần cài
└── .env.example       # File cấu hình mẫu (copy thành .env)
```

## Database

- **Trên máy local:** dùng SQLite (file `db.sqlite3`), không cần cài gì thêm.
- **Khi deploy:** đặt `DATABASE_URL` trong `.env` trỏ tới PostgreSQL, ví dụ
  `DATABASE_URL=postgres://user:password@host:5432/amfinlab`. Không cần sửa code.

## Lưu ý bảo mật

- Không commit file `.env` và `db.sqlite3` lên GitHub (đã được chặn trong `.gitignore`).
- Khi deploy thật: đặt `DEBUG=False`, tạo `SECRET_KEY` mới, và điền `ALLOWED_HOSTS` bằng tên miền của bạn.
