"""Seed the database with sample party categories and products.

Run with:  python -m app.seed
"""

from app.database import Base, SessionLocal, engine
from app.models import Category, Product

CATEGORIES = [
    {
        "slug": "balloons",
        "name_en": "Balloons",
        "name_sk": "Balóny",
        "name_es": "Globos",
        "name_uk": "Повітряні кульки",
        "image_url": "https://images.unsplash.com/photo-1530103862676-de8c9debad1d?w=600",
    },
    {
        "slug": "pokemon",
        "name_en": "Pokémon",
        "name_sk": "Pokémon",
        "name_es": "Pokémon",
        "name_uk": "Покемон",
        "image_url": "https://images.unsplash.com/photo-1613771404784-3a5686aa2be3?w=600",
    },
    {
        "slug": "kids-birthday",
        "name_en": "Kids Birthday",
        "name_sk": "Detské narodeniny",
        "name_es": "Cumpleaños infantil",
        "name_uk": "Дитячий день народження",
        "image_url": "https://images.unsplash.com/photo-1464349095431-e9a21285b5f3?w=600",
    },
    {
        "slug": "adult-party",
        "name_en": "Adult Party",
        "name_sk": "Párty pre dospelých",
        "name_es": "Fiesta de adultos",
        "name_uk": "Вечірка для дорослих",
        "image_url": "https://images.unsplash.com/photo-1533294455009-a77b7557d2d1?w=600",
    },
    {
        "slug": "tableware",
        "name_en": "Tableware",
        "name_sk": "Stolovanie",
        "name_es": "Vajilla",
        "name_uk": "Столові набори",
        "image_url": "https://images.unsplash.com/photo-1621293954908-907159247fc8?w=600",
    },
    {
        "slug": "decorations",
        "name_en": "Decorations",
        "name_sk": "Dekorácie",
        "name_es": "Decoraciones",
        "name_uk": "Прикраси",
        "image_url": "https://images.unsplash.com/photo-1478146896981-b80fe463b330?w=600",
    },
]

PRODUCTS = [
    {
        "slug": "pokemon-cake-topper",
        "category": "pokemon",
        "name_en": "Pokémon Cake Topper Set",
        "name_sk": "Sada ozdôb na tortu Pokémon",
        "name_es": "Set de decoración de pastel Pokémon",
        "name_uk": "Набір топерів для торта Покемон",
        "description_en": "Colorful Pokémon-themed cake topper set for birthday celebrations.",
        "description_sk": "Farebná sada ozdôb na tortu s motívom Pokémon na narodeninové oslavy.",
        "description_es": "Colorido set de decoración de pastel con temática Pokémon para cumpleaños.",
        "description_uk": "Барвистий набір топерів для торта з тематикою Покемон на день народження.",
        "price": 9.99,
        "image_url": "https://images.unsplash.com/photo-1558636508-e0db3814bd1d?w=600",
        "stock": 120,
    },
    {
        "slug": "pokemon-latex-balloons-12pk",
        "category": "pokemon",
        "name_en": "Pokémon Latex Balloons (12 pack)",
        "name_sk": "Latexové balóny Pokémon (12 ks)",
        "name_es": "Globos de látex Pokémon (paquete de 12)",
        "name_uk": "Латексні кульки Покемон (12 шт.)",
        "description_en": "Set of 12 assorted Pokémon latex balloons.",
        "description_sk": "Sada 12 rôznych latexových balónov Pokémon.",
        "description_es": "Juego de 12 globos de látex Pokémon surtidos.",
        "description_uk": "Набір із 12 різних латексних кульок Покемон.",
        "price": 6.49,
        "image_url": "https://images.unsplash.com/photo-1602631985686-1bb0e6a8696e?w=600",
        "stock": 200,
    },
    {
        "slug": "rainbow-latex-balloons-50pk",
        "category": "balloons",
        "name_en": "Rainbow Latex Balloons (50 pack)",
        "name_sk": "Dúhové latexové balóny (50 ks)",
        "name_es": "Globos de látex arcoíris (paquete de 50)",
        "name_uk": "Веселкові латексні кульки (50 шт.)",
        "description_en": "Assorted rainbow colored latex balloons, perfect for any party.",
        "description_sk": "Rôznofarebné dúhové latexové balóny, ideálne na každú párty.",
        "description_es": "Globos de látex de colores del arcoíris, perfectos para cualquier fiesta.",
        "description_uk": "Різнокольорові веселкові латексні кульки, ідеальні для будь-якої вечірки.",
        "price": 8.99,
        "image_url": "https://images.unsplash.com/photo-1527529482837-4698179dc6ce?w=600",
        "stock": 300,
    },
    {
        "slug": "foil-number-balloon-gold",
        "category": "balloons",
        "name_en": "Gold Foil Number Balloon",
        "name_sk": "Zlatý fóliový číselný balón",
        "name_es": "Globo de número de papel dorado",
        "name_uk": "Золота фольгована цифра-кулька",
        "description_en": "Giant gold foil number balloon (0-9 available).",
        "description_sk": "Obrovský zlatý fóliový číselný balón (dostupné 0-9).",
        "description_es": "Globo gigante de número de papel dorado (0-9 disponibles).",
        "description_uk": "Величезна золота фольгована цифра-кулька (доступні 0-9).",
        "price": 4.99,
        "image_url": "https://images.unsplash.com/photo-1550005809-91ad75fb315f?w=600",
        "stock": 150,
    },
    {
        "slug": "happy-birthday-banner",
        "category": "kids-birthday",
        "name_en": "Happy Birthday Banner",
        "name_sk": "Nápis Všetko najlepšie",
        "name_es": "Pancarta de feliz cumpleaños",
        "name_uk": "Банер З Днем Народження",
        "description_en": "Colorful glitter Happy Birthday banner for kids parties.",
        "description_sk": "Farebný trblietavý nápis Všetko najlepšie na detské oslavy.",
        "description_es": "Pancarta brillante de feliz cumpleaños para fiestas infantiles.",
        "description_uk": "Барвистий блискучий банер З Днем Народження для дитячих свят.",
        "price": 5.49,
        "image_url": "https://images.unsplash.com/photo-1464349153735-7db50ed83c84?w=600",
        "stock": 90,
    },
    {
        "slug": "party-hats-10pk",
        "category": "kids-birthday",
        "name_en": "Party Hats (10 pack)",
        "name_sk": "Párty klobúčiky (10 ks)",
        "name_es": "Gorros de fiesta (paquete de 10)",
        "name_uk": "Святкові ковпачки (10 шт.)",
        "description_en": "Set of 10 colorful cone party hats.",
        "description_sk": "Sada 10 farebných kužeľových párty klobúčikov.",
        "description_es": "Juego de 10 gorros de fiesta cónicos de colores.",
        "description_uk": "Набір із 10 барвистих конусних святкових ковпачків.",
        "price": 3.99,
        "image_url": "https://images.unsplash.com/photo-1607344645866-009c320b63e0?w=600",
        "stock": 250,
    },
    {
        "slug": "gold-black-30th-kit",
        "category": "adult-party",
        "name_en": "30th Birthday Party Kit (Gold & Black)",
        "name_sk": "Súprava na 30. narodeniny (zlatá a čierna)",
        "name_es": "Kit de fiesta de 30 cumpleaños (oro y negro)",
        "name_uk": "Набір на 30-річчя (золото та чорний)",
        "description_en": "Elegant gold and black party kit for milestone birthdays.",
        "description_sk": "Elegantná zlato-čierna párty súprava na významné narodeniny.",
        "description_es": "Elegante kit de fiesta dorado y negro para cumpleaños importantes.",
        "description_uk": "Елегантний золото-чорний набір для ювілейних днів народження.",
        "price": 19.99,
        "image_url": "https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=600",
        "stock": 60,
    },
    {
        "slug": "paper-plates-20pk",
        "category": "tableware",
        "name_en": "Paper Plates (20 pack)",
        "name_sk": "Papierové taniere (20 ks)",
        "name_es": "Platos de papel (paquete de 20)",
        "name_uk": "Паперові тарілки (20 шт.)",
        "description_en": "Sturdy disposable paper plates in bright colors.",
        "description_sk": "Pevné jednorazové papierové taniere v jasných farbách.",
        "description_es": "Platos de papel desechables resistentes en colores brillantes.",
        "description_uk": "Міцні одноразові паперові тарілки яскравих кольорів.",
        "price": 4.29,
        "image_url": "https://images.unsplash.com/photo-1530062845289-9109b2c9c868?w=600",
        "stock": 400,
    },
    {
        "slug": "confetti-cannon",
        "category": "decorations",
        "name_en": "Confetti Cannon",
        "name_sk": "Konfetové delo",
        "name_es": "Cañón de confeti",
        "name_uk": "Хлопавка з конфеті",
        "description_en": "Push-pop confetti cannon for a festive surprise.",
        "description_sk": "Vytláčacie konfetové delo pre slávnostné prekvapenie.",
        "description_es": "Cañón de confeti para una sorpresa festiva.",
        "description_uk": "Хлопавка з конфеті для святкового сюрпризу.",
        "price": 2.99,
        "image_url": "https://images.unsplash.com/photo-1513151233558-d860c5398176?w=600",
        "stock": 500,
    },
    {
        "slug": "paper-garland",
        "category": "decorations",
        "name_en": "Tissue Paper Garland",
        "name_sk": "Girlanda z hodvábneho papiera",
        "name_es": "Guirnalda de papel de seda",
        "name_uk": "Гірлянда з тонкого паперу",
        "description_en": "Decorative tissue paper garland, 3 meters long.",
        "description_sk": "Dekoratívna girlanda z hodvábneho papiera, dĺžka 3 metre.",
        "description_es": "Guirnalda decorativa de papel de seda, 3 metros de largo.",
        "description_uk": "Декоративна гірлянда з тонкого паперу, довжина 3 метри.",
        "price": 7.49,
        "image_url": "https://images.unsplash.com/photo-1519671482749-fd09be7ccebf?w=600",
        "stock": 130,
    },
]


def seed() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        slug_to_category: dict[str, Category] = {}
        for data in CATEGORIES:
            category = db.query(Category).filter(Category.slug == data["slug"]).first()
            if not category:
                category = Category(**data)
                db.add(category)
            slug_to_category[data["slug"]] = category
        db.commit()

        for cat in slug_to_category.values():
            db.refresh(cat)

        for data in PRODUCTS:
            existing = db.query(Product).filter(Product.slug == data["slug"]).first()
            if existing:
                continue
            category = slug_to_category[data["category"]]
            payload = {k: v for k, v in data.items() if k != "category"}
            product = Product(category_id=category.id, currency="EUR", is_active=True, **payload)
            db.add(product)
        db.commit()
        print("Seed complete: %d categories, %d products" % (len(CATEGORIES), len(PRODUCTS)))
    finally:
        db.close()


if __name__ == "__main__":
    seed()
