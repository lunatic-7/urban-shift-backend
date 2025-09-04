import json
from django.core.management.base import BaseCommand
from properties.models import Property

class Command(BaseCommand):
    help = "Load sample property data into the database"

    def handle(self, *args, **kwargs):
        sample_data = {
            "property-filters": [
                {
                    "main_image": "https://picsum.photos/id/1018/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1015/600/400",
                        "https://picsum.photos/id/1016/600/400",
                        "https://picsum.photos/id/1019/600/400"
                    ],
                    "title": "Luxury Apartment",
                    "subtitle": "Modern living space",
                    "description": "A beautifully designed luxury apartment with modern amenities, located in the heart of Gurugram.",
                    "location": "Gurugram, Sector 54",
                    "location_map": "https://maps.google.com/?q=Gurugram+Sector+54",
                    "price": 85,
                    "price_unit": "Lakhs",
                    "propertyType": "Residential Apartment",
                    "in_sector": True,
                    "size": 1200,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "3BHK",
                    "has_parking_space": True,
                    "furnishing": "Semi-furnished",
                    "availability": "Ready to Move",
                    "is_featured": False
                },
                {
                    "main_image": "https://picsum.photos/id/1021/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1022/600/400",
                        "https://picsum.photos/id/1023/600/400"
                    ],
                    "title": "Luxury Villa",
                    "subtitle": "Spacious family home",
                    "description": "An exquisite villa with premium finishes, private garden, and modern amenities.",
                    "location": "Delhi, South Extension",
                    "location_map": "https://maps.google.com/?q=Delhi+South+Extension",
                    "price": 250,
                    "price_unit": "Lakhs",
                    "propertyType": "Residential Apartment",
                    "in_sector": False,
                    "size": 2800,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "4BHK",
                    "has_parking_space": True,
                    "furnishing": "Furnished",
                    "availability": "Ready to Move",
                    "is_featured": True
                },
                {
                    "main_image": "https://picsum.photos/id/1031/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1032/600/400",
                        "https://picsum.photos/id/1033/600/400"
                    ],
                    "title": "Premium Office Space",
                    "subtitle": "Prime commercial property",
                    "description": "A strategically located commercial space ideal for businesses in Noida’s business district.",
                    "location": "Noida, Sector 62",
                    "location_map": "https://maps.google.com/?q=Noida+Sector+62",
                    "price": 120,
                    "price_unit": "Lakhs",
                    "propertyType": "Commercial",
                    "in_sector": True,
                    "size": 1600,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "RK",
                    "has_parking_space": True,
                    "furnishing": "Unfurnished",
                    "availability": "Ready to Move",
                    "is_featured": False
                },
                {
                    "main_image": "https://picsum.photos/id/1041/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1042/600/400"
                    ],
                    "title": "Studio Apartment",
                    "subtitle": "Compact city living",
                    "description": "A compact studio apartment perfect for singles or couples in Faridabad.",
                    "location": "Faridabad, Sector 21",
                    "location_map": "https://maps.google.com/?q=Faridabad+Sector+21",
                    "price": 35,
                    "price_unit": "Lakhs",
                    "propertyType": "Residential Apartment",
                    "in_sector": True,
                    "size": 600,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "1BHK",
                    "has_parking_space": False,
                    "furnishing": "Semi-furnished",
                    "availability": "Under Construction",
                    "is_featured": False
                },
                {
                    "main_image": "https://picsum.photos/id/1051/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1052/600/400",
                        "https://picsum.photos/id/1053/600/400"
                    ],
                    "title": "Retail Space",
                    "subtitle": "High street location",
                    "description": "Prime retail space in Connaught Place with high visibility.",
                    "location": "Delhi, Connaught Place",
                    "location_map": "https://maps.google.com/?q=Delhi+Connaught+Place",
                    "price": 380,
                    "price_unit": "Lakhs",
                    "propertyType": "Commercial",
                    "in_sector": False,
                    "size": 1800,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "RK",
                    "has_parking_space": True,
                    "furnishing": "Unfurnished",
                    "availability": "Ready to Move",
                    "is_featured": True
                },
                {
                    "main_image": "https://picsum.photos/id/1061/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1062/600/400"
                    ],
                    "title": "Affordable 2BHK",
                    "subtitle": "Budget-friendly housing",
                    "description": "Perfect starter home with modern facilities at an affordable price.",
                    "location": "Ghaziabad, Indirapuram",
                    "location_map": "https://maps.google.com/?q=Ghaziabad+Indirapuram",
                    "price": 45,
                    "price_unit": "Lakhs",
                    "propertyType": "Affordables",
                    "in_sector": True,
                    "size": 850,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "2BHK",
                    "has_parking_space": True,
                    "furnishing": "Unfurnished",
                    "availability": "Under Construction",
                    "is_featured": False
                },
                {
                    "main_image": "https://picsum.photos/id/1071/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1072/600/400"
                    ],
                    "title": "Co-working Space",
                    "subtitle": "Flexible working solution",
                    "description": "Shared working space designed for startups and freelancers.",
                    "location": "Gurugram, Cyber City",
                    "location_map": "https://maps.google.com/?q=Gurugram+Cyber+City",
                    "price": 60,
                    "price_unit": "Thousand",
                    "propertyType": "Working Space",
                    "in_sector": False,
                    "size": 200,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "RK",
                    "has_parking_space": True,
                    "furnishing": "Furnished",
                    "availability": "Ready to Move",
                    "is_featured": True
                },
                {
                    "main_image": "https://picsum.photos/id/1081/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1082/600/400",
                        "https://picsum.photos/id/1083/600/400"
                    ],
                    "title": "Rental Apartment",
                    "subtitle": "Convenient rental home",
                    "description": "Spacious rental apartment close to metro and markets.",
                    "location": "Delhi, Dwarka",
                    "location_map": "https://maps.google.com/?q=Delhi+Dwarka",
                    "price": 25,
                    "price_unit": "Thousand",
                    "propertyType": "Rental",
                    "in_sector": True,
                    "size": 950,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "2BHK",
                    "has_parking_space": False,
                    "furnishing": "Semi-furnished",
                    "availability": "Ready to Move",
                    "is_featured": False
                },
                {
                    "main_image": "https://picsum.photos/id/1091/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1092/600/400"
                    ],
                    "title": "Corporate Office Floor",
                    "subtitle": "Large commercial office",
                    "description": "Full office floor available for large corporates.",
                    "location": "Noida, Sector 18",
                    "location_map": "https://maps.google.com/?q=Noida+Sector+18",
                    "price": 5,
                    "price_unit": "Crores",
                    "propertyType": "Commercial",
                    "in_sector": False,
                    "size": 6000,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "RK",
                    "has_parking_space": True,
                    "furnishing": "Semi-furnished",
                    "availability": "Under Construction",
                    "is_featured": True
                },
                {
                    "main_image": "https://picsum.photos/id/1101/600/400",
                    "show_images": [
                        "https://picsum.photos/id/1102/600/400",
                        "https://picsum.photos/id/1103/600/400"
                    ],
                    "title": "Family Apartment",
                    "subtitle": "Comfortable suburban living",
                    "description": "3BHK apartment with parks and schools nearby.",
                    "location": "Faridabad, Sector 46",
                    "location_map": "https://maps.google.com/?q=Faridabad+Sector+46",
                    "price": 75,
                    "price_unit": "Lakhs",
                    "propertyType": "Residential Apartment",
                    "in_sector": True,
                    "size": 1350,
                    "size_unit": "sq. ft.",
                    "bhk_rk": "3BHK",
                    "has_parking_space": True,
                    "furnishing": "Furnished",
                    "availability": "Ready to Move",
                    "is_featured": False
                }
            ]
        }


        for item in sample_data["property-filters"]:
            prop, created = Property.objects.update_or_create(
                title=item["title"],
                defaults={
                    "main_image": item["main_image"],
                    "show_image": item["show_images"],
                    "subtitle": item["subtitle"],
                    "description": item["description"],
                    "location": item["location"],
                    "location_map": item["location_map"],
                    "price": item["price"],
                    "price_unit": item["price_unit"],
                    "propertyType": item["propertyType"],
                    "in_sector": item["in_sector"],
                    "size": item["size"],
                    "size_unit": item["size_unit"],
                    "bhk_rk": item["bhk_rk"],
                    "has_parking_space": item["has_parking_space"],
                    "furnishing": item["furnishing"],
                    "availability": item["availability"],
                    "is_featured": item["is_featured"],
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created property: {prop.title}"))
            else:
                self.stdout.write(self.style.WARNING(f"Updated property: {prop.title}"))
