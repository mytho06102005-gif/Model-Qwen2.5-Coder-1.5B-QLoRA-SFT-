# Model-Qwen2.5-Coder-1.5B-QLoRA-SFT-

# Giới thiệu:
Qwen2.5-Coder-1.5B là mô hình ngôn ngữ thuộc dòng Qwen2.5-Coder, được thiết kế để hỗ trợ các nhiệm vụ liên quan đến lập trình và xử lý mã nguồn [3]. Với khả năng hiểu và sinh mã, mô hình có tiềm năng ứng dụng trong bài toán Text-to-SQL, trong đó SQL được xem là một dạng ngôn ngữ truy vấn có cấu trúc.
# Mục tiêu:
Mô hình được sử dụng nhằm học trực tiếp mối quan hệ giữa câu hỏi bằng ngôn ngữ tự nhiên, thông tin về cấu trúc cơ sở dữ liệu và câu lệnh SQL tương ứng thông qua quá trình tinh chỉnh trên tập dữ liệu Text-to-SQL.
# Kiến trúc:
Qwen2.5-Coder-1.5B sử dụng kiến trúc Transformer theo hướng Decoder-only [3]. Mô hình tiếp nhận chuỗi văn bản đầu vào và thực hiện dự đoán token tiếp theo để tạo ra câu lệnh SQL.
# Phương pháp thực hiện:
Đề tài sử dụng phương pháp Supervised Fine-Tuning (SFT) kết hợp với QLoRA để tinh chỉnh mô hình [4].
- Input: Câu hỏi tự nhiên và Database Schema.
- Output: Câu lệnh SQL tương ứng.
- QLoRA: Lượng tử hóa mô hình nền và bổ sung các ma trận tham số LoRA để giảm lượng bộ nhớ cần thiết trong quá trình huấn luyện [4].
- SFT: Sử dụng các cặp dữ liệu đầu vào và đầu ra để mô hình học cách sinh SQL theo yêu cầu.
