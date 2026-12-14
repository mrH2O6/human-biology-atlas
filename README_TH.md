# Human Biology Interactive Atlas V0.1.2 — PWA
## วิธีเปิดบน iPad
1. แตกไฟล์ ZIP บน PC (Extract All).
2. สร้าง public repository ใหม่บน GitHub เช่น human-biology-atlas (หากยอมรับการเผยแพร่สู่สาธารณะ).
3. Upload files ทั้ง 5 ไฟล์ index.html, sw.js, manifest.webmanifest, icon-192.png, icon-512.png ไว้ที่ root ของ repository เดียวกัน และ Commit.
4. Settings > Pages > Build and deployment > Deploy from a branch > main / (root) > Save.
5. เปิด URL HTTPS ที่ GitHub Pages แสดงใน Safari บน iPad. ไม่ใช่หน้า repository หรือหน้า preview ของ ChatGPT.
6. เมื่อภาพและระบบแสดงครบ และสถานะ OFFLINE READY ปรากฏ ให้เลือก Share > Add to Home Screen > Open as Web App (หากมี) > Add.
7. เปิดจากไอคอนขณะมีอินเทอร์เน็ตอีกครั้งจนขึ้น OFFLINE READY จากนั้นปิด Wi-Fi และ cellular แล้วปิด/เปิดแอปใหม่เพื่อทดสอบ. แคชอาจถูกระบบล้างได้ จึงไม่รับประกัน offline ถาวร.
PC ยังสามารถใช้ V0.1.1 แบบไฟล์เดี่ยวเดิมได้.
อย่าอัปโหลด PDF หนังสือหรือข้อมูลส่วนตัวไปด้วย; repository public มองเห็นไฟล์ได้.
อ้างอิง: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
https://support.apple.com/en-kw/guide/ipad/ipad8f1f7a29/ipados
https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers
