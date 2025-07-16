import asyncio
from database import SessionLocal  # это должен быть ваш AsyncSessionLocal
from models import Catalog, CatalogImage

async def seed_data():
    async with SessionLocal() as db:
        # Создание объектов Catalog
        catalog1 = Catalog(
            code="CAT-001",
            article="ART-001",
            width="100cm",
            height="200cm",
            aliquet=5,
            description="Описание 1",
            image_url="https://example.com/img1.jpg",
        )
        catalog2 = Catalog(
            code="CAT-002",
            article="ART-002",
            width="120cm",
            height="220cm",
            aliquet=3,
            description="Описание 2",
            image_url="https://example.com/img2.jpg",
        )

        db.add_all([catalog1, catalog2])
        await db.commit()

        # После commit можно получить id
        await db.refresh(catalog1)
        await db.refresh(catalog2)

        images = [
            CatalogImage(catalog_id=catalog1.id, image_url="https://example.com/cat1_1.jpg"),
            CatalogImage(catalog_id=catalog1.id, image_url="https://example.com/cat1_2.jpg"),
            CatalogImage(catalog_id=catalog2.id, image_url="https://example.com/cat2_1.jpg"),
        ]
        db.add_all(images)
        await db.commit()

    print("✅ Данные успешно добавлены!")

if __name__ == "__main__":
    asyncio.run(seed_data())
