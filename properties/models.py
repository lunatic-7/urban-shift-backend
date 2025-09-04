from django.db import models

class Property(models.Model):
    PRICE_UNITS = [
        ("Thousand", "Thousand"),
        ("Lakhs", "Lakhs"),
        ("Crores", "Crores"),
    ]

    PROPERTY_TYPES = [
        ("Residential Apartment", "Residential Apartment"),
        ("Commercial", "Commercial"),
        ("Working Space", "Working Space"),
        ("Rental", "Rental"),
        ("Affordables", "Affordables"),
    ]

    BHK_RK = [
        ("1BHK", "1BHK"),
        ("2BHK", "2BHK"),
        ("3BHK", "3BHK"),
        ("4BHK", "4BHK"),
        ("5BHK", "5BHK"),
        ("RK", "RK"),
    ]

    FURNISHING = [
        ("Furnished", "Furnished"),
        ("Unfurnished", "Unfurnished"),
        ("Semi-furnished", "Semi-furnished"),
    ]

    AVAILABILITY = [
        ("Ready to Move", "Ready to Move"),
        ("Under Construction", "Under Construction"),
    ]

    property_id = models.AutoField(primary_key=True)
    main_image = models.URLField()
    show_image = models.JSONField(null=True, blank=True)  # store multiple URLs
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    subtitle = models.CharField(max_length=255, null=True, blank=True)
    location = models.CharField(max_length=255)
    location_map = models.URLField(null=True, blank=True)
    price = models.IntegerField()
    price_unit = models.CharField(max_length=20, choices=PRICE_UNITS)
    propertyType = models.CharField(max_length=50, choices=PROPERTY_TYPES)
    in_sector = models.BooleanField(default=False)
    size = models.IntegerField(null=True, blank=True)
    size_unit = models.CharField(max_length=50, null=True, blank=True)
    bhk_rk = models.CharField(max_length=10, choices=BHK_RK)
    has_parking_space = models.BooleanField(default=False)
    furnishing = models.CharField(max_length=20, choices=FURNISHING)
    availability = models.CharField(max_length=20, choices=AVAILABILITY)
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.title
