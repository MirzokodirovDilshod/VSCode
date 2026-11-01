# 1.Database da katta bo'lsa qilinadigan birinchi ish query optimization deb ataladi
# 2.Keyin indexingdan foydalanamiz ya'ni hammasiga misol uchun harfga qarab yoku raqamga qarab qidirishni qo'yiladi

# Yuqorida 2 tasi ham kuchi yetmasa

# 3.Replication qilamiz
# Replicatsiya bu misol uchun A B C degan 3 ta database yaratiladi POST/PUT/DELETE (yozish) so'rovlari esa A ga boradi har qanchadir vaqtda database lar yangilanib bir biri bilan ma'lumot almashib bir biriga o'xshab oladi GET so'rovlari B vs C (replica/slave) ga boradi 
# Osonroq eslab qolish uchun Torrent qanday ishlasa huddi shunday database lar bir biriga o'xshaydi

# Undanda optimizatsiya qilish ushun

# Sharding qilish kerak bo'ladi
# Sharding har xil algoritm beriladi misol uchun toq ID dagilar boshqa databseda juftlar boshqasida yoki istalgan boshqa algoritm beriladi