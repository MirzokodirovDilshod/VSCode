# Python Backend Intervyu — Savollar va Javoblar

---

## 1. Mutable va Immutable obyektlar

**Immutable** — yaratilgandan keyin qiymati o'zgarmaydigan obyektlar: `int`, `float`, `str`, `tuple`, `bool`, `frozenset`.

**Mutable** — yaratilgandan keyin ichki qiymati o'zgarishi mumkin bo'lgan obyektlar: `list`, `dict`, `set`.

```python
# Immutable misol - str
s = "salom"
s2 = s
s += " dunyo"
print(s)   # salom dunyo
print(s2)  # salom  (o'zgarmadi, yangi obyekt yaratildi)

# Mutable misol - list
lst = [1, 2, 3]
lst2 = lst
lst.append(4)
print(lst)   # [1, 2, 3, 4]
print(lst2)  # [1, 2, 3, 4]  (ikkalasi ham o'zgardi, chunki bir xil obyektga ishora qiladi)
```

**Intervyuda aytish kerak:** Mutable obyektlarni funksiyaga argument sifatida uzatganda ehtiyot bo'lish kerak, chunki funksiya ichida o'zgartirilsa, asl obyekt ham o'zgaradi (side effect).

---

## 2. `is` va `==` farqi

- `==` — qiymatlarni solishtiradi (equality)
- `is` — xotiradagi manzilni solishtiradi (identity), ya'ni ikkala o'zgaruvchi bir xil obyektga ishora qilyaptimi

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True  - qiymatlari bir xil
print(a is b)  # False - lekin xotirada boshqa-boshqa obyektlar
print(a is c)  # True  - c aynan a ga ishora qiladi

# Kichik integerlar va stringlar bilan Python cache qiladi
x = 5
y = 5
print(x is y)  # True (small int cache -256 dan 256 gacha)
```

**Qachon ishlatiladi:** `is` odatda `None` bilan solishtirishda ishlatiladi: `if x is None:`

---

## 3. if / elif / else

Shartlarni tekshirish uchun ishlatiladi. Python yuqoridan pastga qarab shartlarni tekshiradi, birinchi `True` bo'lgan blokni bajaradi.

```python
def baholash(ball):
    if ball >= 90:
        return "A'lo"
    elif ball >= 70:
        return "Yaxshi"
    elif ball >= 50:
        return "Qoniqarli"
    else:
        return "Qoniqarsiz"

print(baholash(85))  # Yaxshi
```

---

## 4. `for` va `while` farqi

- `for` — ma'lum bir ketma-ketlik (list, range, string va h.k.) bo'yicha aylanish uchun ishlatiladi, iteratsiyalar soni oldindan ma'lum.
- `while` — shart `True` bo'lguncha ishlaydi, iteratsiyalar soni oldindan noma'lum bo'lishi mumkin.

```python
# for - ma'lum ketma-ketlik bo'yicha
for i in range(5):
    print(i)

# while - shart asosida
n = 0
while n < 5:
    print(n)
    n += 1
```

**Intervyuda aytish mumkin:** `while` odatda foydalanuvchi inputini kutish, server so'rovlarini qayta-qayta tekshirish kabi holatlarda ishlatiladi.

---

## 5. `break` va `continue`

- `break` — siklni to'liq to'xtatadi
- `continue` — joriy iteratsiyani tashlab, keyingisiga o'tadi

```python
# break
for i in range(10):
    if i == 5:
        break
    print(i)  # 0,1,2,3,4

# continue
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)  # faqat toq sonlar: 1,3,5,7,9
```

---

## 6. Function nima

Funksiya — qayta-qayta ishlatiladigan kod bloki. Kodni tartiblash, takrorlanishning oldini olish (DRY - Don't Repeat Yourself) uchun ishlatiladi.

```python
def summa(a, b):
    """Ikki sonni qo'shadi"""
    return a + b

natija = summa(3, 5)
print(natija)  # 8
```

---

## 7. `return` operatori

Funksiyaning ishlashini to'xtatadi va natijani chaqirgan joyga qaytaradi. `return` bo'lmasa, funksiya `None` qaytaradi.

```python
def kvadrat(x):
    return x * x

def logging_misol(x):
    print("hisoblanmoqda...")
    return x * x
    print("bu qator hech qachon ishlamaydi")  # unreachable code

print(kvadrat(4))  # 16
```

---

## 8. `try / except / finally`

Xatolarni (exceptions) boshqarish uchun ishlatiladi. Dastur ishdan chiqmasligi uchun kerak.

- `try` — xato bo'lishi mumkin bo'lgan kod
- `except` — xato yuz berganda bajariladigan kod
- `finally` — xato bo'lsa ham, bo'lmasa ham har doim bajariladi (masalan, faylni yopish, connectionni yopish)

```python
def bolish(a, b):
    try:
        natija = a / b
    except ZeroDivisionError:
        print("Nolga bo'lib bo'lmaydi!")
        return None
    except TypeError:
        print("Noto'g'ri tur kiritildi!")
        return None
    else:
        print("Xatosiz bajarildi")
        return natija
    finally:
        print("Amal yakunlandi")  # har doim ishlaydi

print(bolish(10, 2))
print(bolish(10, 0))
```

**Backend intervyuda muhim:** Database connection, file yoki API so'rovlarida `finally` bilan resurslarni yopish odatiy holat.

---

## 9. Generator nima

Generator — qiymatlarni bir vaqtning o'zida xotiraga yuklamasdan, `yield` yordamida birma-bir "generatsiya qiladigan" funksiya. Katta hajmdagi ma'lumotlar bilan ishlashda xotirani tejaydi.

```python
def sonlar_generatori(n):
    for i in range(n):
        yield i * i

gen = sonlar_generatori(5)
for son in gen:
    print(son)  # 0, 1, 4, 9, 16

# Katta faylni qatorma-qator o'qish - xotira tejaydi
def fayl_oqish(path):
    with open(path) as f:
        for line in f:
            yield line.strip()
```

**Qachon ishlatiladi:** Katta ma'lumotlar bazasi natijalarini, log fayllarni, stream ma'lumotlarni qayta ishlashda.

---

## 10. Iterator va Generator farqi

**Iterator** — `__iter__()` va `__next__()` metodlariga ega har qanday obyekt. Generator - bu iteratorning bir turi, lekin yozish uchun oddiyroq.

```python
# Iterator - class orqali
class Sanoq:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.limit:
            self.current += 1
            return self.current
        raise StopIteration

for son in Sanoq(3):
    print(son)  # 1, 2, 3

# Generator - xuddi shu vazifa, ammo qisqaroq
def sanoq_gen(limit):
    current = 1
    while current <= limit:
        yield current
        current += 1
```

**Farqi:** Har bir generator — iterator, lekin har bir iterator generator emas. Generator `yield` bilan avtomatik `__iter__`/`__next__` ni o'zi yaratadi, kod ancha qisqa bo'ladi.

---

## 11. List comprehension

Listlarni qisqa va o'qilishi oson tarzda yaratish usuli. Oddiy `for` siklidan ko'ra tezroq va qisqaroq.

```python
# Oddiy for sikli bilan
kvadratlar = []
for i in range(10):
    kvadratlar.append(i ** 2)

# List comprehension bilan
kvadratlar = [i ** 2 for i in range(10)]

# Shart bilan
juft_sonlar = [i for i in range(20) if i % 2 == 0]

# Dict comprehension ham bor
kvadrat_dict = {i: i**2 for i in range(5)}
```

**Afzalligi:** Kod qisqaroq, o'qilishi oson, ko'p hollarda tezroq ishlaydi (chunki C darajasida optimallashtirilgan).

---

## 12. `*args` va `**kwargs`

- `*args` — funksiyaga noma'lum sondagi **pozitsion** argumentlarni uzatish uchun (tuple sifatida keladi)
- `**kwargs` — funksiyaga noma'lum sondagi **kalit-qiymat** argumentlarni uzatish uchun (dict sifatida keladi)

```python
def summa(*args):
    return sum(args)

print(summa(1, 2, 3, 4))  # 10

def user_yarat(**kwargs):
    for kalit, qiymat in kwargs.items():
        print(f"{kalit}: {qiymat}")

user_yarat(ism="Ali", yosh=25, shahar="Toshkent")

# Ikkalasini birga ishlatish
def funksiya(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

funksiya(1, 2, ism="Vali", yosh=30)
```

**Backendda qachon ishlatiladi:** API funksiyalarida moslashuvchan parametrlar qabul qilishda, decorator yozishda, wrapper funksiyalarda juda ko'p ishlatiladi.

---

## 13. Decorator nima

Decorator — boshqa funksiyani o'zgartirmasdan, uning atrofiga qo'shimcha funksionallik (logging, autentifikatsiya, vaqtni o'lchash va h.k.) qo'shish uchun ishlatiladigan funksiya.

```python
import time
import functools

def vaqt_olchash(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        natija = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} {end - start:.4f} soniyada bajarildi")
        return natija
    return wrapper

@vaqt_olchash
def sekin_funksiya():
    time.sleep(1)
    return "tayyor"

sekin_funksiya()
```

**Real loyihalarda ishlatilishi:**
- Flask/Django'da `@app.route()`, `@login_required` kabi
- Loglash (logging)
- Keshlash (caching) — `@lru_cache`
- Ruxsatlarni tekshirish (authentication/authorization)
- API'da so'rovlarni tekshirish (validation)

```python
# Real misol: login tekshirish decorator
def login_required(func):
    @functools.wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user.get("is_authenticated"):
            raise PermissionError("Avval tizimga kiring!")
        return func(user, *args, **kwargs)
    return wrapper

@login_required
def profil_korish(user):
    return f"{user['ism']} ning profili"
```

---

## 14. `__init__` metodi

`__init__` — class'dan yangi obyekt (instance) yaratilganda avtomatik chaqiriladigan maxsus metod (constructor). Obyektning boshlang'ich holatini (atributlarini) o'rnatish uchun ishlatiladi.

```python
class User:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh
        print(f"{ism} nomli user yaratildi")

    def salom(self):
        return f"Salom, men {self.ism}, {self.yosh} yoshdaman"

user1 = User("Ali", 25)   # __init__ avtomatik chaqiriladi
print(user1.salom())      # Salom, men Ali, 25 yoshdaman
```

**Muhim:** `__init__` obyekt yaratishning o'zi emas (buni `__new__` bajaradi), balki obyekt yaratilgandan keyin uni "sozlaydi" (initialize qiladi).

---

## 15. Amaliy topshiriq: dict, list va Fibonachchi sonlari

### a) List va Dict bilan ishlash misoli

```python
studentlar = [
    {"ism": "Ali", "ball": 85},
    {"ism": "Vali", "ball": 92},
    {"ism": "Guli", "ball": 70},
]

# Eng yuqori ballli studentni topish
eng_yaxshi = max(studentlar, key=lambda s: s["ball"])
print(eng_yaxshi)  # {'ism': 'Vali', 'ball': 92}

# Ballari bo'yicha saralash
saralangan = sorted(studentlar, key=lambda s: s["ball"], reverse=True)
for s in saralangan:
    print(s["ism"], s["ball"])

# Ism -> ball dict yaratish (dict comprehension)
ism_ball = {s["ism"]: s["ball"] for s in studentlar}
print(ism_ball)  # {'Ali': 85, 'Vali': 92, 'Guli': 70}

# O'rtacha ballni hisoblash
ortacha = sum(s["ball"] for s in studentlar) / len(studentlar)
print(f"O'rtacha ball: {ortacha:.2f}")
```

### b) Fibonachchi sonlari — bir nechta usul

```python
# 1-usul: Oddiy sikl bilan (eng samarali - O(n))
def fibonachchi_sikl(n):
    natija = []
    a, b = 0, 1
    for _ in range(n):
        natija.append(a)
        a, b = b, a + b
    return natija

print(fibonachchi_sikl(10))
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


# 2-usul: Rekursiya bilan (sodda, lekin katta n uchun sekin - O(2^n))
def fibonachchi_rekursiv(n):
    if n <= 1:
        return n
    return fibonachchi_rekursiv(n - 1) + fibonachchi_rekursiv(n - 2)

print([fibonachchi_rekursiv(i) for i in range(10)])


# 3-usul: Generator bilan (xotira tejamkor, katta n uchun qulay)
def fibonachchi_generator(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

print(list(fibonachchi_generator(10)))


# 4-usul: lru_cache bilan optimallashtirilgan rekursiya (memoization)
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_memo(n):
    if n <= 1:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)

print(fib_memo(30))  # tez ishlaydi, chunki natijalar keshlanadi
```

**Intervyuda muhim nuqta:** Agar sizdan Fibonachchi so'ralsa va "eng samarali usulni yozing" deyilsa — **sikl (iterative)** yoki **memoization** bilan yozish kerak, oddiy rekursiya katta `n` larda juda sekin ishlaydi (eksponensial murakkablik).

---

## 16. OOP ning 4 ta asosiy prinsipi

Object-Oriented Programming (OOP) 4 ta asosiy ustunga tayanadi:

1. **Encapsulation (inkapsulyatsiya)** — ma'lumot va uni boshqaruvchi metodlarni bitta obyekt ichida birlashtirish, tashqi aralashuvdan himoya qilish
2. **Inheritance (meros olish)** — bir class boshqa class'ning xususiyat va metodlarini meros qilib olishi
3. **Polymorphism (ko'p shakllilik)** — bir xil metod nomi turli class'larda turlicha ishlashi
4. **Abstraction (abstraksiya)** — murakkab implementatsiya detallarini yashirib, faqat kerakli interfeysni ko'rsatish

```python
# Barcha 4 prinsipni ko'rsatuvchi umumiy misol quyida keltirilgan
```

Quyida har biri alohida-alohida batafsil tushuntiriladi.

---

## 17. Encapsulation nima

Encapsulation — ma'lumotlarni (atributlarni) to'g'ridan-to'g'ri tashqaridan o'zgartirishdan himoya qilish, ular bilan faqat maxsus metodlar orqali ishlash imkonini berish. Python'da bu nomlash konvensiyasi orqali amalga oshiriladi:

- `public` — oddiy nom: `self.ism`
- `_protected` — bitta underscore, "faqat ichkarida ishlatilsin" degan tavsiya (majburiy emas)
- `__private` — ikkita underscore, name mangling orqali tashqaridan to'g'ridan-to'g'ri kirish qiyinlashtiriladi

```python
class BankHisob:
    def __init__(self, egasi, balans):
        self.egasi = egasi          # public
        self.__balans = balans      # private

    def balansni_korish(self):
        return self.__balans

    def pul_qoshish(self, summa):
        if summa > 0:
            self.__balans += summa
        else:
            raise ValueError("Summa musbat bo'lishi kerak")

    def pul_yechish(self, summa):
        if summa > self.__balans:
            raise ValueError("Balansda yetarli mablag' yo'q")
        self.__balans -= summa

hisob = BankHisob("Ali", 1000)
hisob.pul_qoshish(500)
print(hisob.balansni_korish())  # 1500

# print(hisob.__balans)  # AttributeError - to'g'ridan-to'g'ri kira olmaydi
print(hisob._BankHisob__balans)  # 1500 - name mangling orqali baribir mumkin, lekin tavsiya etilmaydi
```

**Nima uchun kerak:** Ma'lumotlarning noto'g'ri o'zgartirilishidan himoya qiladi (masalan, balans manfiy bo'lib qolmasligi uchun), kodni xavfsiz va boshqariladigan qiladi.

---

## 18. Inheritance nima

Inheritance — bitta class (child/subclass) boshqa class'ning (parent/superclass) atribut va metodlarini meros qilib olishi. Bu kodni qayta yozmasdan, mavjud funksionallikni kengaytirish imkonini beradi.

```python
class Hayvon:
    def __init__(self, ism):
        self.ism = ism

    def ovoz_chiqar(self):
        return "Qandaydir tovush"

    def malumot(self):
        return f"Men {self.ism}man"

class It(Hayvon):          # Hayvon dan meros oladi
    def ovoz_chiqar(self):  # metodni override qiladi
        return "Vov-vov!"

class Mushuk(Hayvon):
    def ovoz_chiqar(self):
        return "Myov!"

it = It("Bobik")
mushuk = Mushuk("Murka")

print(it.malumot())        # Men Bobikman (parent'dan meros)
print(it.ovoz_chiqar())    # Vov-vov! (override qilingan)
print(mushuk.ovoz_chiqar()) # Myov!

# super() bilan parent metodini chaqirish
class Ishchi(Hayvon):
    def __init__(self, ism, lavozim):
        super().__init__(ism)   # parent'ning __init__ini chaqiradi
        self.lavozim = lavozim
```

**Kodni qayta ishlatishga yordami:** Umumiy logikani parent class'da bir marta yozib, barcha child class'lar uni qayta ishlatadi — kod takrorlanmaydi (DRY prinsipi).

---

## 19. Polymorphism nima

Polymorphism — bir xil nomdagi metod turli class'larda turlicha (o'ziga xos) ishlashi. Bu bir xil interfeys orqali turli obyektlar bilan bir xil tarzda ishlash imkonini beradi.

```python
class Shakl:
    def yuza(self):
        raise NotImplementedError

class Tortburchak(Shakl):
    def __init__(self, en, boy):
        self.en = en
        self.boy = boy
    def yuza(self):
        return self.en * self.boy

class Doira(Shakl):
    def __init__(self, radius):
        self.radius = radius
    def yuza(self):
        return 3.14 * self.radius ** 2

shakllar = [Tortburchak(4, 5), Doira(3)]

# Polymorphism - bir xil metod (yuza), turli natija
for shakl in shakllar:
    print(f"{shakl.__class__.__name__} yuzasi: {shakl.yuza()}")

# Natija:
# Tortburchak yuzasi: 20
# Doira yuzasi: 28.26
```

Python'da polymorphism yana **duck typing** orqali ham namoyon bo'ladi: "agar u o'rdakdek yursa va o'rdakdek g'ag'illasa, demak u o'rdak" — obyektning class'i emas, balki qanday metodlarga ega ekanligi muhim.

```python
def ovoz_eshittir(hayvon):
    print(hayvon.ovoz_chiqar())  # qaysi class ekanligi muhim emas, faqat metod bo'lsa bo'ldi

ovoz_eshittir(it)      # Vov-vov!
ovoz_eshittir(mushuk)  # Myov!
```

---

## 20. Abstraction nima

Abstraction — murakkab ichki implementatsiya detallarini foydalanuvchidan yashirib, faqat kerakli, soddalashtirilgan interfeysni ko'rsatish. Python'da `abc` (Abstract Base Class) moduli orqali amalga oshiriladi.

```python
from abc import ABC, abstractmethod

class TolovUsuli(ABC):
    @abstractmethod
    def tolov_qil(self, summa):
        pass   # implementatsiya yo'q, faqat "shart" qo'yiladi

class KartaTolov(TolovUsuli):
    def tolov_qil(self, summa):
        return f"{summa} so'm kartadan yechildi"

class NaqdTolov(TolovUsuli):
    def tolov_qil(self, summa):
        return f"{summa} so'm naqd to'landi"

# tolov = TolovUsuli()  # TypeError! Abstract class'dan to'g'ridan-to'g'ri obyekt yaratib bo'lmaydi

karta = KartaTolov()
print(karta.tolov_qil(50000))  # 50000 so'm kartadan yechildi
```

**Qachon ishlatiladi:** Katta loyihalarda, masalan turli to'lov tizimlari, turli database driverlar yoki turli notification kanallari (email, sms, push) uchun umumiy "shartnoma" (interfeys) belgilashda. Bu har bir yangi implementatsiya bir xil metodlarga ega bo'lishini kafolatlaydi va backend arxitekturasini tartibli qiladi.

---

## 21. Instance variable va class variable farqi

- **Instance variable** — har bir obyektga (instance) tegishli, alohida qiymatga ega bo'lgan o'zgaruvchi. `self.` orqali yaratiladi.
- **Class variable** — barcha obyektlar uchun umumiy, class darajasida bitta joyda saqlanadigan o'zgaruvchi.

```python
class Ishchi:
    kompaniya = "TechCorp"   # class variable - barchaga umumiy

    def __init__(self, ism, maosh):
        self.ism = ism        # instance variable - har biriga alohida
        self.maosh = maosh    # instance variable

ishchi1 = Ishchi("Ali", 3000)
ishchi2 = Ishchi("Vali", 3500)

print(ishchi1.kompaniya)  # TechCorp
print(ishchi2.kompaniya)  # TechCorp

# Class variable'ni class orqali o'zgartirsak - barchasiga ta'sir qiladi
Ishchi.kompaniya = "NewTechCorp"
print(ishchi1.kompaniya)  # NewTechCorp
print(ishchi2.kompaniya)  # NewTechCorp

# Lekin instance orqali o'zgartirsak - faqat o'shа obyektga tegishli yangi atribut yaratiladi
ishchi1.kompaniya = "MyOwnCorp"
print(ishchi1.kompaniya)  # MyOwnCorp (faqat ishchi1 uchun)
print(ishchi2.kompaniya)  # NewTechCorp (o'zgarmadi)
```

**Qachon ishlatiladi:** Class variable — barcha obyektlar uchun umumiy bo'lgan sozlamalar yoki hisoblagichlar uchun (masalan, yaratilgan obyektlar sonini sanash). Instance variable — har bir obyektning o'ziga xos ma'lumotlari uchun.

```python
class Foydalanuvchi:
    soni = 0   # nechta foydalanuvchi yaratilganini sanaydi

    def __init__(self, ism):
        self.ism = ism
        Foydalanuvchi.soni += 1

Foydalanuvchi("Ali")
Foydalanuvchi("Vali")
print(Foydalanuvchi.soni)  # 2
```

---

## 22. Instance method, class method va static method farqi

| Turi | Birinchi parametr | Nimaga kirish huquqi bor | Qachon ishlatiladi |
|---|---|---|---|
| Instance method | `self` | instance va class atributlariga | obyekt ma'lumotlari bilan ishlaganda |
| Class method | `cls` | faqat class atributlariga | class darajasidagi amallar, alternative constructor |
| Static method | yo'q | hech qanday avtomatik kirish yo'q | class bilan mantiqan bog'liq, lekin self/cls kerak bo'lmagan yordamchi funksiya |

```python
class Sana:
    def __init__(self, kun, oy, yil):
        self.kun = kun
        self.oy = oy
        self.yil = yil

    # Instance method - obyektning o'z ma'lumotlari bilan ishlaydi
    def korsat(self):
        return f"{self.kun}.{self.oy}.{self.yil}"

    # Class method - alternative constructor sifatida ko'p ishlatiladi
    @classmethod
    def stringdan_yarat(cls, sana_str):
        kun, oy, yil = map(int, sana_str.split("-"))
        return cls(kun, oy, yil)   # yangi obyekt yaratib qaytaradi

    # Static method - mantiqan Sana bilan bog'liq, lekin obyekt/class ma'lumoti kerak emas
    @staticmethod
    def kabisa_yilmi(yil):
        return yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)


# Instance method ishlatish
sana1 = Sana(11, 7, 2026)
print(sana1.korsat())  # 11.7.2026

# Class method orqali boshqa formatdan obyekt yaratish
sana2 = Sana.stringdan_yarat("25-12-2025")
print(sana2.korsat())  # 25.12.2025

# Static method - obyekt yaratmasdan ham chaqirish mumkin
print(Sana.kabisa_yilmi(2024))  # True
print(Sana.kabisa_yilmi(2023))  # False
```

**Intervyuda muhim nuqta:** `@classmethod` ko'pincha **alternative constructor** yaratishda (masalan, JSON yoki string'dan obyekt yaratish) ishlatiladi. `@staticmethod` esa class bilan mantiqan bog'liq, lekin `self` yoki `cls` ga ehtiyoj sezmaydigan yordamchi (utility) funksiyalar uchun ishlatiladi — masalan validatsiya funksiyalari.

---

## 23. Primary key nima

Primary key (PK) — jadvaldagi har bir qatorni **noyob (unique)** tarzda aniqlaydigan ustun (yoki ustunlar guruhi). U `NULL` bo'lishi mumkin emas va jadvalda faqat bitta primary key bo'ladi.

```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    ism VARCHAR(100),
    email VARCHAR(100) UNIQUE
);
```

```python
# Django modelida - id avtomatik ravishda primary key bo'ladi
from django.db import models

class User(models.Model):
    ism = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    # id maydoni Django tomonidan avtomatik qo'shiladi (AutoField, primary_key=True)

# Xohlasangiz o'zingiz belgilashingiz ham mumkin
class Product(models.Model):
    sku = models.CharField(max_length=50, primary_key=True)  # id o'rniga sku PK bo'ladi
    nomi = models.CharField(max_length=200)
```

**Qachon ishlatiladi:** Har doim — har bir jadval qatorlarni bir-biridan ajratish, boshqa jadvallar bilan bog'lanish (foreign key orqali) va tez qidiruv uchun primary key'ga muhtoj.

---

## 24. Foreign key nima

Foreign key (FK) — bir jadvaldagi ustun boshqa jadvalning primary key'iga ishora qiladi. Jadvallar orasida bog'lanish (relationship) yaratadi va ma'lumotlar yaxlitligini (referential integrity) ta'minlaydi.

```sql
CREATE TABLE orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    summa DECIMAL(10, 2),
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

```python
# Django modelida
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    summa = models.DecimalField(max_digits=10, decimal_places=2)

# Foydalanish
user = User.objects.get(id=1)
order = Order.objects.create(user=user, summa=150000)

# Bog'liq obyektlarni olish
user.orders.all()          # shu user'ning barcha buyurtmalari (related_name orqali)
order.user.ism             # order orqali user ma'lumotiga kirish
```

**Vazifasi:**
- Jadvallar orasida mantiqiy bog'lanish yaratadi (masalan, bitta user'ning ko'p order'lari bo'lishi mumkin — one-to-many)
- `on_delete` parametri orqali bog'liq ma'lumot o'chirilganda nima bo'lishini belgilaydi (`CASCADE`, `SET_NULL`, `PROTECT` va h.k.)
- Ma'lumotlar bazasida "yetim" (orphan) yozuvlar paydo bo'lishining oldini oladi

---

## 25. Index nima va query performance'ga ta'siri

Index — ma'lumotlar bazasida qidiruvni tezlashtirish uchun yaratiladigan qo'shimcha struktura (odatda B-tree). Kitobning oxiridagi alifbo tartibidagi ko'rsatkichga o'xshaydi — indexsiz butun jadvalni (`full table scan`) qidirish o'rniga, to'g'ridan-to'g'ri kerakli qatorga o'tish imkonini beradi.

```sql
-- Index yaratish
CREATE INDEX idx_email ON users(email);

-- Composite (bir nechta ustunli) index
CREATE INDEX idx_user_status ON orders(user_id, status);
```

```python
# Django modelida
class User(models.Model):
    email = models.EmailField(db_index=True)   # yakka index

    class Meta:
        indexes = [
            models.Index(fields=["ism", "yosh"]),  # composite index
        ]
```

**Query performance'ga ta'siri:**
- **O'qish (SELECT)** tezlashadi — index bo'lmasa DB har bir qatorni tekshiradi (O(n)), index bilan qidiruv logarifmik bo'ladi (O(log n))
- **Yozish (INSERT/UPDATE/DELETE)** biroz sekinlashadi — chunki har bir o'zgarishda index ham yangilanishi kerak
- Shuning uchun index'lar faqat tez-tez `WHERE`, `JOIN`, `ORDER BY` da ishlatiladigan ustunlarga qo'yiladi, har bir ustunga qo'yish shart emas

**Intervyuda aytish mumkin:** Index — trade-off: o'qish tezlashadi, lekin yozish va xotira sarfi ortadi. Shuning uchun index'larni oqilona tanlash kerak.

---

## 26. N+1 query problem nima va uni qanday hal qilish

**N+1 problem** — bitta query orqali N ta obyekt olib, keyin har bir obyekt uchun alohida-alohida qo'shimcha query yuborilganda yuzaga keladi. Natijada 1 ta query o'rniga N+1 ta query bajariladi — bu performance'ni juda yomonlashtiradi.

```python
# YOMON - N+1 problem
orders = Order.objects.all()          # 1-query: barcha orderlarni oladi
for order in orders:
    print(order.user.ism)             # har bir order uchun QOSHIMCHA query (N ta)
# Jami: 1 + N ta query bajariladi
```

**Yechim: `select_related` va `prefetch_related`**

```python
# YAXSHI - select_related (ForeignKey / OneToOne uchun, SQL JOIN ishlatadi)
orders = Order.objects.select_related("user").all()   # faqat 1 ta query (JOIN bilan)
for order in orders:
    print(order.user.ism)   # qo'shimcha query yo'q

# YAXSHI - prefetch_related (ManyToMany yoki reverse ForeignKey uchun)
users = User.objects.prefetch_related("orders").all()  # 2 ta query (lekin N emas)
for user in users:
    print(user.orders.all())   # qo'shimcha query yo'q
```

**Farqi:**
- `select_related` — SQL `JOIN` orqali bitta query'da barchasini oladi. ForeignKey/OneToOne uchun mos.
- `prefetch_related` — alohida query yuborib, natijalarni Python darajasida bog'laydi. ManyToMany va reverse FK uchun mos (JOIN bilan olib bo'lmaydigan holatlar).

**Intervyuda muhim:** Bu backend intervyularda eng ko'p so'raladigan performance savollaridan biri — Django Debug Toolbar yoki `django.db.connection.queries` orqali N+1 muammosini aniqlash mumkinligini ham aytish yaxshi taassurot qoldiradi.

---

## 27. Transaction nima va ACID prinsiplari

**Transaction** — bir nechta database amallarini (INSERT, UPDATE, DELETE) bitta "bo'linmas" blok sifatida bajarish. Yoki barcha amallar muvaffaqiyatli bajariladi (`commit`), yoki birortasi xato bersa, barchasi bekor qilinadi (`rollback`) — yarim bajarilgan holat qolmaydi.

```python
# Django'da transaction
from django.db import transaction

def pul_kochirish(jonatuvchi_id, qabul_qiluvchi_id, summa):
    with transaction.atomic():
        jonatuvchi = User.objects.select_for_update().get(id=jonatuvchi_id)
        qabul_qiluvchi = User.objects.select_for_update().get(id=qabul_qiluvchi_id)

        if jonatuvchi.balans < summa:
            raise ValueError("Balansda yetarli mablag' yo'q")

        jonatuvchi.balans -= summa
        qabul_qiluvchi.balans += summa

        jonatuvchi.save()
        qabul_qiluvchi.save()
        # Agar shu yerda xato yuz bersa, ikkala save() ham ROLLBACK qilinadi
```

**Nega kerak:** Pul o'tkazish kabi amallarda — agar birinchi hisobdan pul yechilib, ikkinchi hisobga qo'shilmasa (masalan server tushib qolsa), pul "yo'qolib qoladi". Transaction bunday holatning oldini oladi.

**ACID prinsiplari:**

| Prinsip | Ma'nosi |
|---|---|
| **Atomicity** (bo'linmaslik) | Transaction ichidagi barcha amallar yoki to'liq bajariladi, yoki umuman bajarilmaydi |
| **Consistency** (izchillik) | Transaction'dan oldin va keyin database har doim to'g'ri (valid) holatda qoladi, qoidalar (constraints) buzilmaydi |
| **Isolation** (izolyatsiya) | Bir vaqtda ishlayotgan transaction'lar bir-biriga xalaqit bermaydi, go'yo ketma-ket bajarilayotgandek ishlaydi |
| **Durability** (barqarorlik) | Transaction `commit` bo'lgach, natija doimiy saqlanadi — server o'chib qolsa ham ma'lumot yo'qolmaydi |

---

## 28. Normallashtirish (Normalization)

Normallashtirish — ma'lumotlar bazasini **takrorlanishlar (redundancy)** va **anomaliyalardan** (insert/update/delete anomaliyalari) xoli qilish uchun jadvallarni tartibli tarzda mayda jadvallarga bo'lish jarayoni.

**Normal formalar (asosiylari):**

**1NF (birinchi normal forma):** Har bir ustun faqat bitta (atomik) qiymatga ega bo'lishi kerak, takrorlanuvchi guruhlar bo'lmasligi kerak.

```
# NOTO'G'RI (1NF buzilgan)
| id | ism | telefonlar          |
|----|-----|----------------------|
| 1  | Ali | 998901234, 998907654 |   <- bir katakda bir nechta qiymat

# TO'G'RI (1NF)
| id | ism |          | telefon_id | user_id | raqam      |
|----|-----|          |------------|---------|------------|
| 1  | Ali |          | 1          | 1       | 998901234  |
                       | 2          | 1       | 998907654  |
```

**2NF:** 1NF + barcha ustunlar butun primary key'ga bog'liq bo'lishi kerak (composite key'da qisman bog'liqlik bo'lmasligi kerak).

**3NF:** 2NF + ustunlar orasida tranzitiv bog'liqlik bo'lmasligi kerak (ya'ni bir ustun boshqa non-key ustunga bog'liq bo'lmasligi kerak).

```python
# NOTO'G'RI - order jadvalida user_email ham saqlanmoqda (tranzitiv bog'liqlik)
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    user_email = models.EmailField()   # bu User jadvalida bor, takrorlanish!

# TO'G'RI - normallashtirilgan, email User jadvalidan olinadi
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # order.user.email orqali kerak bo'lganda olamiz
```

**Nega kerak:**
- Ma'lumotlar takrorlanishini kamaytiradi (xotira tejaydi)
- Update anomaliyasi oldini oladi (bir joyda o'zgartirilib, boshqa joyda eski ma'lumot qolib ketishi)
- Ma'lumotlar yaxlitligini oshiradi

**Denormalizatsiya haqida ham bilish kerak:** Ba'zan (masalan, o'qish tezligi juda muhim bo'lgan, `JOIN`lar qimmatga tushadigan tizimlarda) ataylab denormalizatsiya qilinadi — bu performance uchun ongli trade-off. Intervyuda buni bilish plyus ball beradi.

---

## 29. Background task nima va qachon ishlatiladi

Background task — foydalanuvchini kutdirmasdan, so'rov-javob (request-response) siklidan tashqarida, alohida bajariladigan vazifa. Foydalanuvchi darhol javob oladi, og'ir ish esa fonda davom etadi.

```python
# YOMON - foydalanuvchi email jo'natilishini kutadi (sekin, 3-5 soniya)
def register_view(request):
    user = User.objects.create(...)
    send_welcome_email(user)   # sinxron, foydalanuvchini ushlab turadi
    return Response({"status": "ok"})

# YAXSHI - email background task sifatida jo'natiladi
def register_view(request):
    user = User.objects.create(...)
    send_welcome_email.delay(user.id)   # darhol qaytadi, email fonda jo'natiladi
    return Response({"status": "ok"})
```

**Qachon ishlatiladi:**
- Email/SMS/push-notification jo'natish
- Fayl/video qayta ishlash (masalan video konvertatsiya qilish — aynan LMS loyihangizdagi kabi)
- Hisobot (report) generatsiya qilish
- Tashqi API'larga og'ir so'rovlar yuborish
- Ma'lumotlarni ommaviy (bulk) import/export qilish
- Rejalashtirilgan (scheduled) vazifalar — masalan, muddati o'tgan subscription'larni tekshirish

---

## 30. Celery nima va nima uchun kerak

Celery — Python uchun eng mashhur **distributed task queue** (taqsimlangan vazifalar navbati) kutubxonasi. U background task'larni asosiy Django/Flask jarayonidan tashqarida, alohida "worker" jarayonlarda bajarish imkonini beradi.

```python
# celery.py - Celery ilovasini sozlash
from celery import Celery

app = Celery("lms_project", broker="redis://localhost:6379/0")

# tasks.py
from celery import shared_task

@shared_task
def send_welcome_email(user_id):
    user = User.objects.get(id=user_id)
    # email jo'natish logikasi
    print(f"{user.email} ga xush kelibsiz emaili jo'natildi")
    return "yuborildi"

# views.py - task'ni chaqirish
send_welcome_email.delay(user.id)          # asinxron chaqirish, darhol qaytadi
send_welcome_email.apply_async(countdown=60)  # 60 soniyadan keyin bajarilsin
```

**Nima uchun kerak:**
- Og'ir/sekin ishlarni asosiy web-server jarayonidan ajratadi — API tezroq javob beradi
- Rejalashtirilgan vazifalar uchun `Celery Beat` bilan birga ishlaydi (masalan, har kuni tunda muddati o'tgan obunalarni tekshirish)
- Xatolik yuz berganda avtomatik qayta urinish (`retry`) imkoniyati bor
- Bir nechta worker orqali parallel ishlashni ta'minlaydi (masalan, 100 ta video bir vaqtda konvertatsiya qilinishi mumkin)

**LMS loyihangiz uchun misol:** Telegram bot orqali to'lov screenshoti tasdiqlanganda, foydalanuvchiga kursga kirish huquqini berish va xabar yuborishni Celery task sifatida bajarish mumkin.

---

## 31. Celery'da broker nima vazifa bajaradi

**Broker (message broker)** — Celery'ning "pochta bo'limi": Django ilovasi (producer) task'larni brokerga navbat (queue) sifatida joylashtiradi, Celery worker'lar esa brokerdan task'larni olib, bajaradi. Eng ko'p ishlatiladigan broker'lar: **Redis** va **RabbitMQ**.

```
[Django app] --task yuboradi--> [Broker (Redis/RabbitMQ)] --task oladi--> [Celery Worker]
                                                                                |
                                                                          bajaradi
                                                                                |
                                                                                v
                                                                        [Result Backend]
                                                                     (natija saqlanadi, ixtiyoriy)
```

```python
# settings.py - Redis'ni broker sifatida sozlash
CELERY_BROKER_URL = "redis://localhost:6379/0"
CELERY_RESULT_BACKEND = "redis://localhost:6379/1"   # natijalarni saqlash uchun (ixtiyoriy)
```

**Vazifasi:**
- Django (producer) va Celery worker'lar (consumer) o'rtasida vositachi bo'ladi — ular to'g'ridan-to'g'ri bir-biri bilan bog'lanmaydi
- Task'larni navbatga joylashtiradi va worker bo'sh bo'lganda unga uzatadi
- Bir nechta worker bo'lsa, task'larni ular orasida taqsimlaydi (load balancing)
- Django va worker'lar turli serverlarda ishlashi mumkin — broker ularni bog'lovchi markaz bo'ladi

**Intervyuda aytish mumkin:** Redis odatda tezligi va soddaligi uchun tanlanadi, RabbitMQ esa murakkabroq routing va kafolatlangan yetkazib berish (guaranteed delivery) kerak bo'lganda ishlatiladi.

---

## 32. Docker nima va backend development'da qanday foyda beradi

Docker — ilovani barcha kerakli bog'liqliklari (dependencies, kutubxonalar, muhit sozlamalari) bilan birga **container** ichiga "qadoqlab", istalgan muhitda bir xil tarzda ishlashini ta'minlovchi platforma.

```dockerfile
# Oddiy Django loyiha uchun Dockerfile misoli
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000"]
```

**Backend development'da beradigan foydasi:**
- **"Mening kompyuterimda ishlaydi" muammosini yo'q qiladi** — barcha dasturchilarda, staging va production'da bir xil muhit
- Yangi dasturchi loyihaga qo'shilganda, Python/Postgres/Redis'ni qo'lda o'rnatish o'rniga bitta buyruq bilan (`docker compose up`) hamma narsa ishga tushadi
- Muhitlarni izolyatsiya qiladi — bir loyihaning bog'liqliklari boshqasiga ta'sir qilmaydi
- Deploy qilish soddalashadi — production serverda ham xuddi shu image ishlatiladi
- Mikroservis arxitekturasida har bir servisni alohida container qilib ishga tushirish oson

---

## 33. Docker image va container farqi

- **Image** — ilova va uning barcha bog'liqliklarini o'z ichiga olgan **statik, o'zgarmas shablon** (Dockerfile asosida yaratiladi). Klass (class)ga o'xshaydi.
- **Container** — image'dan yaratilgan **ishlayotgan nusxa** (running instance). Obyekt (instance)ga o'xshaydi.

```bash
# Image yaratish (Dockerfile asosida)
docker build -t lms-backend:1.0 .

# Image'dan container ishga tushirish
docker run -d --name lms-container -p 8000:8000 lms-backend:1.0

# Bir xil image'dan bir nechta container yaratish mumkin
docker run -d --name lms-container-2 -p 8001:8000 lms-backend:1.0

# Mavjud image va containerlarni ko'rish
docker images        # barcha image'lar
docker ps            # ishlayotgan container'lar
docker ps -a         # barcha container'lar (to'xtatilganlari ham)
```

**Oddiy tahlil:** Image — retsept (yoki class), container — shu retsept bo'yicha tayyorlangan taom (yoki obyekt). Bitta image'dan xohlagancha container yaratish mumkin, har biri bir-biridan mustaqil ishlaydi.

---

## 34. Dockerfile nima va nima uchun kerak

Dockerfile — Docker image'ni qanday qurish (build qilish) kerakligini bosqichma-bosqich tavsiflovchi matnli fayl (instruksiyalar to'plami).

```dockerfile
FROM python:3.12-slim              # 1. Asosiy image (base image) tanlanadi

WORKDIR /app                        # 2. Ishchi papka belgilanadi

COPY requirements.txt .             # 3. Bog'liqliklar fayli nusxalanadi
RUN pip install --no-cache-dir -r requirements.txt   # 4. Kutubxonalar o'rnatiladi

COPY . .                            # 5. Qolgan loyiha fayllari nusxalanadi

EXPOSE 8000                         # 6. Qaysi port ochilishini bildiradi

CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000"]
# 7. Container ishga tushganda bajariladigan buyruq
```

**Nima uchun kerak:**
- Ilovani qanday build qilish kerakligini kod sifatida (Infrastructure as Code) hujjatlashtiradi — og'zaki yoki qo'llanma o'rniga aniq fayl bor
- Har safar bir xil natijani beradi (reproducible builds)
- Versiya nazorati (Git) orqali kuzatish mumkin — Dockerfile o'zgarishlarini ham commit qilib boriladi
- CI/CD pipeline'larda avtomatik image qurish uchun asos bo'ladi

**Muhim maslahat (intervyuda plyus beradi):** Layer caching haqida bilish yaxshi — shuning uchun `requirements.txt` alohida `COPY` qilinib, o'rnatiladi, keyin qolgan kod nusxalanadi: agar faqat kod o'zgarsa, kutubxonalarni qayta o'rnatish shart bo'lmaydi, build tezroq bo'ladi.

---

## 35. Docker Compose nima va qachon ishlatiladi

Docker Compose — bir nechta container'ni (masalan Django + PostgreSQL + Redis + Celery worker) **bitta konfiguratsiya fayli** (`docker-compose.yml`) orqali birgalikda tavsiflash va boshqarish uchun ishlatiladigan vosita.

```yaml
# docker-compose.yml
version: "3.9"

services:
  web:
    build: .
    command: gunicorn myproject.wsgi:application --bind 0.0.0.0:8000
    ports:
      - "8000:8000"
    depends_on:
      - db
      - redis
    environment:
      - DATABASE_URL=postgres://user:pass@db:5432/lms_db

  db:
    image: postgres:16
    environment:
      - POSTGRES_DB=lms_db
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7

  celery_worker:
    build: .
    command: celery -A myproject worker -l info
    depends_on:
      - redis
      - db

volumes:
  postgres_data:
```

```bash
docker compose up -d          # barcha servislarni fonda ishga tushirish
docker compose down           # barcha servislarni to'xtatish
docker compose logs -f web    # web service loglarini kuzatish
```

**Qachon ishlatiladi:** Ilova bir nechta bog'liq servislardan iborat bo'lganda (web-server + database + cache + task queue kabi). Har bir servisni qo'lda alohida `docker run` bilan ishga tushirish va ular orasidagi tarmoq (network) bog'lanishini sozlash o'rniga, bitta fayl va bitta buyruq (`docker compose up`) bilan butun tizim ishga tushadi. Bu ayniqsa **local development** muhitida juda qulay — LMS loyihangizdagi kabi Django + Postgres + Redis + Celery birgalikda ishlaydigan tizimlar uchun ideal.

---

## 36. API endpoint sekin ishlasa — muammoni aniqlash va optimizatsiya qadamlari

Bu tez-tez so'raladigan amaliy (practical) savol. Tizimli yondashuv bilan javob berish kerak:

**1-qadam: Aniqlash (profiling/monitoring)**
```python
# Django Debug Toolbar - local muhitda query sonini va vaqtini ko'rish
# django-silk yoki Sentry - production'da monitoring

# Qo'lda query sonini tekshirish
from django.db import connection
print(len(connection.queries))   # nechta query bajarilgani
```

**2-qadam: Ehtimoliy sabablarni tekshirish**
- **N+1 query problem bormi?** — `select_related`/`prefetch_related` ishlatilganmi tekshirish
- **Index yetishmayaptimi?** — `WHERE`, `ORDER BY`, `JOIN`da ishlatiladigan ustunlarda index bormi
- **Ortiqcha ma'lumot olinyaptimi?** — `.only()`, `.values()` bilan faqat kerakli ustunlarni olish mumkinmi
- **Serializer ichida og'ir hisob-kitoblar bormi?** — masalan har bir obyekt uchun alohida hisoblash
- **Tashqi API/servisga sinxron so'rov ketyaptimi?** — background task'ga o'tkazish kerakmi

```python
# Optimizatsiya misoli
# OLDIN - sekin
courses = Course.objects.all()
for course in courses:
    print(course.instructor.ism, course.category.nomi, course.students.count())

# KEYIN - tezroq
courses = Course.objects.select_related("instructor", "category") \
                         .prefetch_related("students") \
                         .only("nomi", "narxi")
```

**3-qadam: Caching qo'shish** — tez-tez o'zgarmaydigan, ko'p so'raladigan ma'lumotlarni keshlash (quyida batafsil)

**4-qadam: Pagination** — katta ro'yxatlarni bir vaqtda to'liq qaytarmasdan, sahifalab (paginate) berish

```python
# DRF pagination
class CourseListView(generics.ListAPIView):
    queryset = Course.objects.all()
    pagination_class = PageNumberPagination
```

**5-qadam: Async/background task'ga o'tkazish** — javob berishga bevosita zarur bo'lmagan ishlarni (log yozish, email, statistika yangilash) Celery'ga topshirish

**6-qadam: Database darajasida optimizatsiya** — sekin query'larni `EXPLAIN ANALYZE` bilan tekshirish, kerak bo'lsa index qo'shish yoki query'ni qayta yozish

**Intervyuda tuzilma muhim:** Aniqlash (measure) → sabab topish (diagnose) → yechish (fix) → qayta o'lchash (verify) tartibida javob berish, "bilib-bilmay" har xil narsani sanab chiqishdan ko'ra ancha yaxshi taassurot qoldiradi.

---

## 37. Caching nima va qachon ishlatiladi

Caching — tez-tez so'raladigan, lekin kamdan-kam o'zgaradigan ma'lumotlarni tezkor xotirada (masalan Redis yoki memory'da) saqlab, keyingi so'rovlarda database'ga qayta-qayta murojaat qilmasdan, tayyor natijani darhol qaytarish.

```python
# Django + Redis cache misoli
from django.core.cache import cache

def get_popular_courses():
    natija = cache.get("popular_courses")   # avval keshdan tekshiriladi
    if natija is None:
        # keshda yo'q bo'lsa, database'dan olinadi (sekin amal)
        natija = list(Course.objects.filter(is_popular=True).values())
        cache.set("popular_courses", natija, timeout=60 * 15)   # 15 daqiqaga keshlanadi
    return natija

# Django view'da cache decorator bilan
from django.views.decorators.cache import cache_page

@cache_page(60 * 15)   # 15 daqiqa keshlanadi
def course_list_view(request):
    ...

# DRF'da cache ishlatish
from rest_framework.response import Response
from django.core.cache import cache

class PopularCoursesView(APIView):
    def get(self, request):
        data = cache.get("popular_courses")
        if not data:
            data = CourseSerializer(Course.objects.filter(is_popular=True), many=True).data
            cache.set("popular_courses", data, timeout=900)
        return Response(data)
```

**Qachon ishlatiladi:**
- Ko'p o'qiladigan, kam o'zgaradigan ma'lumotlar (masalan, kurslar katalogi, kategoriyalar ro'yxati)
- Og'ir hisob-kitob talab qiladigan natijalar (masalan, statistik hisobotlar, dashboard ma'lumotlari)
- Tashqi API'lardan olingan ma'lumotlar (masalan valyuta kursi, tashqi to'lov tizimi statusi)
- Session ma'lumotlari, autentifikatsiya tokenlari

**Cache invalidation (keshni yangilash) muhim muammo:** Ma'lumot o'zgarganda (masalan yangi kurs qo'shilganda), eski kesh ham yangilanishi yoki o'chirilishi kerak, aks holda foydalanuvchi eskirgan ma'lumotni ko'radi.

```python
def create_course(request):
    course = Course.objects.create(...)
    cache.delete("popular_courses")   # kurs qo'shilganda eski keshni o'chirish
    return Response(...)
```

**Intervyuda aytish mumkin:** "Cache invalidation va nomlash — informatikadagi eng qiyin ikki muammodan biri" degan mashhur gap bor (Phil Karlton). Bu keshlashning eng nozik joyi ekanligini bilishingiz yaxshi taassurot qoldiradi.

---

## 38. Git nima

Git — kod tarixini kuzatib boruvchi, taqsimlangan (distributed) **version control system** (versiya nazorati tizimi). Kodning har bir o'zgarishini saqlab boradi, bir nechta dasturchi bir loyiha ustida parallel ishlash imkonini beradi, va kerak bo'lsa istalgan avvalgi holatga qaytarish mumkin.

```bash
git --version          # Git o'rnatilganini tekshirish
git config --global user.name "Azizbek"
git config --global user.email "azizbek@example.com"
```

**Nima uchun kerak:**
- Kod tarixini saqlaydi — qachon, kim, nima o'zgartirganini bilish mumkin
- Xato qilingan o'zgarishlarni bekor qilish (`revert`) imkonini beradi
- Bir nechta dasturchi bir vaqtda turli feature'lar ustida ishlashi mumkin (branch orqali)
- Kodni backup sifatida saqlaydi (GitHub/GitLab kabi remote repo'larda)

---

## 39. Repository (repo) nima va qaysi turlari bor

**Repository** — loyihaning barcha fayllari, ularning tarixi va o'zgarishlari saqlanadigan "ombor". Ikki turi bor:

- **Local repository** — dasturchining o'z kompyuterida joylashgan repo (`git init` orqali yaratiladi)
- **Remote repository** — masalan GitHub, GitLab, Bitbucket'da joylashgan, boshqalar bilan ulashiladigan markaziy repo

```bash
# Local repo yaratish
git init

# Remote repo bilan bog'lash
git remote add origin https://github.com/username/lms-backend.git

# Mavjud remote repo'ni klonlash (local nusxasini yaratish)
git clone https://github.com/username/lms-backend.git

# O'zgarishlarni remote'ga jo'natish / remote'dan olish
git push origin main
git pull origin main
```

**Public vs Private repo:** GitHub kabi platformalarda repo ochiq (hamma ko'ra oladi) yoki yopiq (faqat ruxsat berilganlar ko'ra oladi) bo'lishi mumkin — bu ham "tur" sifatida so'ralishi mumkin intervyuda.

---

## 40. Commit nima va u nima vazifa bajaradi

Commit — kod tarixidagi "saqlash nuqtasi" (snapshot). Muayyan o'zgarishlar to'plamini tavsif (message) bilan birga doimiy ravishda repo tarixiga yozib qo'yadi.

```bash
# Fayllardagi o'zgarishlarni ko'rish
git status

# O'zgarishlarni "staging area"ga qo'shish
git add courses/models.py
git add .              # barcha o'zgargan fayllarni qo'shish

# Commit qilish - tavsif bilan
git commit -m "Course modeliga narx maydoni qo'shildi"

# Commit tarixini ko'rish
git log
git log --oneline      # qisqartirilgan ko'rinishda
```

**Vazifasi:**
- Har bir commit — loyihaning ma'lum bir vaqtdagi holatini "muhrlaydi", kerak bo'lsa o'sha holatga qaytish mumkin
- Yaxshi commit message'lar loyiha tarixini o'qiladigan qiladi (nima, nega o'zgargani tushunarli bo'ladi)
- Kichik, mantiqiy commit'lar qilish yaxshi amaliyot hisoblanadi — bitta commit bitta aniq o'zgarishni ifodalashi kerak

```bash
# Muayyan commit'ga qaytish (misol)
git checkout <commit_hash>

# Oxirgi commit'ni bekor qilish (o'zgarishlarni saqlab qolib)
git reset --soft HEAD~1
```

---

## 41. Branch nima va u qanday ishlatiladi

Branch (shoxobcha) — asosiy kod tarixidan ajralib chiqadigan mustaqil "yo'nalish". Yangi feature ustida ishlash, xato tuzatish yoki eksperiment qilishda asosiy kodni (`main`/`master`) buzmasdan ishlash imkonini beradi.

```bash
# Yangi branch yaratish va o'sha branch'ga o'tish
git checkout -b feature/payment-telegram-bot

# Yoki yangi Git versiyasida
git switch -c feature/payment-telegram-bot

# Mavjud branch'larni ko'rish
git branch

# Boshqa branch'ga o'tish
git checkout main

# Branch'ni o'chirish (merge qilingandan keyin)
git branch -d feature/payment-telegram-bot
```

**Qanday ishlatiladi (odatiy workflow):**
```
main (production-ready kod)
  │
  ├── develop (asosiy rivojlanish branch'i)
  │     │
  │     ├── feature/course-catalog     <- yangi feature ustida ishlash
  │     ├── feature/telegram-payment   <- boshqa feature
  │     └── bugfix/login-error         <- xato tuzatish
```

**Nima uchun kerak:**
- Bir nechta dasturchi bir vaqtda turli feature'lar ustida bir-biriga xalaqit bermasdan ishlaydi
- `main` branch har doim ishlaydigan (stable) holatda qoladi
- Feature tayyor bo'lgach, kod review (Pull Request) orqali tekshirilib, keyin `main`ga qo'shiladi

---

## 42. Merge nima va conflict paydo bo'lsa uni qanday hal qilamiz

**Merge** — bir branch'dagi o'zgarishlarni boshqa branch'ga birlashtirish jarayoni. Odatda feature branch tayyor bo'lgach, uni `main`/`develop`ga qo'shish uchun ishlatiladi.

```bash
git checkout main
git merge feature/telegram-payment
```

**Merge conflict** — Git ikkala branch'da **bir xil qatorlar boshqa-boshqa tarzda o'zgartirilganini** avtomatik birlashtira olmaganda yuzaga keladi. Bunda Git conflict'ni qo'lda hal qilishni so'raydi.

```python
# Conflict yuzaga kelgan fayl ichida Git shunday belgilaydi:
<<<<<<< HEAD
DISCOUNT_PERCENT = 10   # main branch'dagi qiymat
=======
DISCOUNT_PERCENT = 15   # feature branch'dagi qiymat
>>>>>>> feature/telegram-payment
```

**Conflict'ni hal qilish qadamlari:**

1. `git status` orqali qaysi fayllarda conflict borligini ko'rish
2. Har bir conflict fayl ichiga kirib, `<<<<<<<`, `=======`, `>>>>>>>` belgilari orasidagi kodni ko'rib chiqish
3. Qaysi versiya to'g'ri ekanligini hal qilish — birini tanlash, ikkalasini birlashtirish, yoki umuman boshqacha yozish
4. Belgilarni (`<<<<<<<` va h.k.) o'chirib, faylni to'g'rilangan holatga keltirish
5. `git add <fayl>` bilan hal qilingan faylni belgilash
6. `git commit` bilan merge'ni yakunlash (odatda avtomatik merge commit message tayyor bo'ladi)

```bash
# Conflict'ni hal qilgandan keyin
git add courses/settings.py
git commit -m "Merge conflict hal qilindi: chegirma foizi"
```

**Intervyuda aytish mumkin:** Conflict'lardan qochish uchun tez-tez `main`dan o'z branch'ingizga `pull`/`merge` qilib turish, kichik va tez-tez commit qilish yaxshi amaliyot hisoblanadi. Katta, uzoq vaqt davomida alohida yashab kelgan branch'lar odatda ko'proq conflict keltirib chiqaradi.

---

## Qo'shimcha maslahat

Intervyu paytida har bir savolga javob berayotganda:
1. Avval **qisqa ta'rif** bering
2. Keyin **kichik kod misoli** yozing
3. Agar bilsangiz, **qachon/qayerda ishlatilishini** (real loyiha misoli) qo'shing — bu sizni boshqa nomzodlardan ajratib turadi
4. Murakkablik (time/space complexity) haqida savol berilsa, tayyor turing (masalan Fibonachchi uchun O(n) vs O(2^n))

Omad tilayman! 🚀
