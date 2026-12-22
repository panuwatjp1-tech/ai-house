# หนังใหญ่สีทอง

โค้ดวาดคลิปซีรีส์พระประจำวันเกิด (EP4 ผู้ชายวันพฤหัส) ไม่ใช้เครดิตภาพ

1. `gcc -O3 -march=native -ffast-math -shared -fPIC blit.c -o blit.so -lm` และวางฟอนต์ Kanit-Black/Bold/Medium.ttf ไว้โฟลเดอร์เดียวกัน
2. `film.py s 1` สร้าง S.pkl แล้ว `film2.py s 0.75` ดูภาพตัวอย่างทุกฉาก
3. `film2.py r <เฟรมเริ่ม> <เฟรมจบ> out.mp4` เรนเดอร์
4. เสียงพากย์วางเป็น vo.mp3 จับเวลาใน cap.json แล้วรัน `snd2.py`
