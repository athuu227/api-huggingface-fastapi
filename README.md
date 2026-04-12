# API Phân Tích Cảm Xúc Văn Bản

## 1. Thông tin sinh viên
- Họ tên: Nguyễn Huỳnh Anh Thư
- MSSV: 24120227
- Lớp: 24CTT5

## 2. Mô hình
- Tên mô hình: distilbert-base-uncased-finetuned-sst-2-english
- Link: https://huggingface.co/distilbert-base-uncased-finetuned-sst-2-english

## 3. Mô tả chức năng
Hệ thống xây dựng một Web API bằng FastAPI để thực hiện phân tích cảm xúc văn bản.

Người dùng gửi một đoạn văn bản tiếng Anh vào hệ thống, API sẽ trả về:
- `POSITIVE`: cảm xúc tích cực
- `NEGATIVE`: cảm xúc tiêu cực

## 4. Hướng dẫn cài đặt
```bash
pip install -r requirements.txt
```

## 5. Hướng dẫn chạy
```bash
py -m uvicorn app:app --reload
```

## 6. Hướng dẫn gọi API
- `GET /` : giới thiệu hệ thống
- `GET /health` : kiểm tra trạng thái
- `POST /predict` : dự đoán cảm xúc

### Request
```json
{
  "text": "I love this movie"
}
```

### Response
```json
{
  "success": true,
  "input": "I love this movie",
  "result": [
    {
      "label": "POSITIVE",
      "score": 0.999
    }
  ]
}
```

## 7. Video demo
Link: https://drive.google.com/file/d/1qe9fzLafDZ317YzO5ZbJI0WsHtULZ7HY/view?usp=drive_link