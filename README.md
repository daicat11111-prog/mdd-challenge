# mdd-challenge

Khung thí nghiệm MDD dùng wav2vec2 và CTC.

## Cấu trúc

```text
.
├── data/                 # không đưa lên git (vocab.json, split csv nhỏ thì được)
├── src/
│   ├── data.py           # Dataset, collator, load audio
│   ├── vocab.py          # xây vocab
│   ├── model.py          # wav2vec2 + head CTC
│   ├── train.py          # vòng train
│   ├── decode.py         # giải mã CTC
│   └── metrics.py        # F1, DER, PER
├── configs/              # mỗi model một file cấu hình
├── notebooks/
└── README.md
```

## Quy ước

- Không commit dữ liệu audio hoặc artifact lớn trong `data/`.
- Có thể commit các file phân chia nhỏ trong `data/splits/` dưới dạng CSV.
- Các file cấu hình huấn luyện được đặt trong `configs/`.
- Chạy script từ thư mục gốc của repository.
