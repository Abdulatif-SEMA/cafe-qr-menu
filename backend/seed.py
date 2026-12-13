from backend.database import CafeInfo, MenuItem, SessionLocal

db = SessionLocal()

if db.query(CafeInfo).count() == 0:
  db.add(
      CafeInfo(
          name="ALAI KITCHEN",
          phone="+996 555 000 000",
          address_ru="г. Ош, ул. Ленина, 100",
          address_ky="Ош ш., Ленин көч., 100",
          address_en="100 Lenin St, Osh",
      )
  )

items = [
    MenuItem(
        category="drinks",
        name_ru="Капучино",
        name_ky="Капучино",
        name_en="Cappuccino",
        desc_ru="Эспрессо с нежной молочной пенкой",
        desc_ky="Назик сүт көбүгү кошулган эспрессо",
        desc_en="Espresso with velvety steamed milk foam",
        price=180,
        image_url="",
        is_available=True,
    ),
    MenuItem(
        category="drinks",
        name_ru="Облепиховый лимонад",
        name_ky="Чычырканак лимонады",
        name_en="Sea Buckthorn Lemonade",
        desc_ru="Освежающий домашний лимонад с ягодами облепихи",
        desc_ky="Чычырканак мөмөсү кошулган сергитүүчү лимонад",
        desc_en="Refreshing homemade lemonade with sea buckthorn berries",
        price=210,
        image_url="",
        is_available=True,
    ),
    MenuItem(
        category="food",
        name_ru="Говяжий бургер",
        name_ky="Уй этинен бургер",
        name_en="Beef Burger",
        desc_ru="Сочная котлета из говядины, сыр чеддер, картофель фри",
        desc_ky="Ширелүү уй эти, чеддер сыры, фри картошкасы",
        desc_en="Juicy beef patty, cheddar cheese, crispy french fries",
        price=420,
        image_url="",
        is_available=True,
    ),
    MenuItem(
        category="food",
        name_ru="Паста Карбонара",
        name_ky="Карбонара пастасы",
        name_en="Pasta Carbonara",
        desc_ru="Спагетти в сливочном соусе с беконом и пармезаном",
        desc_ky="Бекон жана пармезан кошулган каймак соусундагы спагетти",
        desc_en="Spaghetti in creamy sauce with bacon and parmesan",
        price=390,
        image_url="",
        is_available=True,
    ),
    MenuItem(
        category="desserts",
        name_ru="Чизкейк Нью-Йорк",
        name_ky="Нью-Йорк чизкейги",
        name_en="New York Cheesecake",
        desc_ru="Классический нежный чизкейк с ягодным соусом",
        desc_ky="Мөмө соусу кошулган классикалык назик чизкейк",
        desc_en="Classic creamy cheesecake with berry sauce",
        price=260,
        image_url="",
        is_available=True,
    ),
]

if db.query(MenuItem).count() == 0:
  db.add_all(items)

db.commit()
print("База и данные кафе обновлены!")
db.close()