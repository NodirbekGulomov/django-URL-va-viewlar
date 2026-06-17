**Uyga vazifa: Django URL va Viewlar bilan ishlash**

**Talablar**

1. Django loyihasi va uning ichida bitta app yarating.  
2. Quyidagi viewlarni yarating:  
* `/` — "Welcome to my Django project" matnini qaytarsin.  
* `/about/` — o'zingiz haqingizda qisqacha ma'lumot qaytarsin.  
* `/contact/` — telefon yoki email ma'lumotini qaytarsin.  
3. Path parametrlar bilan ishlang:  
* `/hello/<name>/` — foydalanuvchi ismini qabul qilib, `"Hello, <name>!"` ko'rinishida javob qaytarsin.  
* `/square/<number>/` — berilgan sonning kvadratini hisoblab qaytarsin.  
* `/profile/<username>/` — foydalanuvchi profilini ko'rsatuvchi matn qaytarsin.  
4. Query parametrlar bilan ishlang:  
* `/search/?q=python`

   Natija:  
   `"You searched for: python"`

* Agar `q` parametri yuborilmasa:

   `"Search keyword not provided"`

5. Kalkulyator endpointi yarating:  
* `/add/?a=10&b=20`

   Natija:

   `"Result: 30"`

* Agar parametrlar yuborilmasa yoki noto'g'ri formatda bo'lsa, foydalanuvchiga mos xatolik xabari qaytaring.

