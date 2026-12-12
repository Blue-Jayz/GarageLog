# All the constants for the application

import os

#The Directory and file paths
DATA_DIRECTORY = "data"
IMAGES_DIRECTORY = "car_images"
USERS_CSV_PATH = os.path.join(DATA_DIRECTORY, "users.csv")
CARS_CSV_PATH = os.path.join(DATA_DIRECTORY, "cars.csv")
RECORDS_CSV_PATH = os.path.join(DATA_DIRECTORY, "maintenance_records.csv")

#Headers for the CSV files
USERS_HEADERS = ["user_id", "username", "password_hash", "salt"]
CARS_HEADERS = ["car_id", "user_id", "make", "model", "year", "body_type", "current_mileage"]
RECORDS_HEADERS = ["record_id", "car_id", "service_type", "date", "mileage", "cost", "notes"]

#Some formatting
DATE_FORMAT = "%Y-%m-%d"

#Dropdown menu values
SERVICE_TYPES = [
    "Oil and Filter Change",
    "Transmission Fluid Service",
    "Coolant Flush and Antifreeze",
    "Brake Fluid Flush",
    "Power Steering Fluid Flush",
    "Differential / Transfer Case Fluid",
    "Windshield Washer Fluid Refill",
    "Tire Rotation",
    "Tire Balancing",
    "Wheel Alignment",
    "Tire Replacement",
    "Flat Tire Repair / Patch",
    "TPMS Sensor Service",
    "Brake Inspection",
    "Brake Pad Replacement",
    "Brake Rotor Replacement / Resurfacing",
    "Brake Caliper Replacement",
    "Brake Line / Hose Repair",
    "Engine Air Filter Replacement",
    "Cabin Air Filter Replacement",
    "Fuel Filter Replacement",
    "Spark Plug Replacement",
    "Ignition Coil Replacement",
    "Timing Belt / Chain Replacement",
    "Serpentine / Drive Belt Replacement",
    "Fuel System / Injector Cleaning",
    "Throttle Body Cleaning",
    "PCV Valve Replacement",
    "Water Pump Replacement",
    "Thermostat Replacement",
    "Radiator Service / Replacement",
    "Battery Testing / Replacement",
    "Alternator Replacement",
    "Starter Motor Replacement",
    "Headlight / Taillight Bulb Replacement",
    "Fuse / Relay Replacement",
    "Shocks / Struts Replacement",
    "Ball Joint / Control Arm Replacement",
    "Tie Rod / Steering Rack Service",
    "Wheel Bearing Replacement",
    "CV Axle / Boot Replacement",
    "Exhaust / Muffler Repair",
    "Catalytic Converter Service",
    "Oxygen (O2) Sensor Replacement",
    "Emissions / Smog Check",
    "A/C Recharge / Refrigerant Service",
    "A/C Compressor / Condenser Repair",
    "Heater Core Service",
    "Wiper Blade Replacement",
    "Multi-Point Inspection",
    "State Safety Inspection",
    "Pre-Purchase Inspection",
    "Check Engine Light Diagnostics",

    "Other (write in notes)"
]

BODY_TYPE_IMAGES = {
    "Sedan": "sedan.png",
    "Coupe": "coupe.png",
    "Hatchback": "hatchback.png",
    "Station Wagon": "station_wagon.png",
    "Convertible / Cabriolet": "convertable.png",
    "Roadster": "roadster.png",
    "Sports Car": "sports_car.png",
    "Microcar / Kei Car": "microcar-keicar.png",
    "Limousine": "limousine.png",
    "SUV": "suv.png",
    "Compact SUV": "Compact SUV.png",
    "Mid-Size SUV": "mid-size suv.png",
    "Full-Size SUV": "full-size SUV.png",
    "Crossover (CUV)": "crossover.png",
    "Pickup Truck": "pickup truck.png",
    "Compact Pickup": "compact truck.png",
    "Full-Size Pickup": "fullsize pickup truck.png",
    "Heavy-Duty Truck": "heavyduty truck.png",
    "Flatbed Truck": "flatbed truck.png",
    "Chassis Cab": "chassis cab.png",
    "Off-Road / 4x4": "offroad 4x4.png",
    "Minivan": "minivan.png",
    "Cargo Van": "cargo van.png",
    "Passenger Van": "passenger van.png",
    "Camper Van / RV": "campervan-rv.png",
    "Box Truck": "box truck.png",
    "Utility / Service Truck": "utility service truck.png",
    "Bus / Shuttle": "bus-shuttle.png",
    "Other": "other.png",
}

BODY_TYPES = list(BODY_TYPE_IMAGES.keys())

CAR_MAKES_MODELS = {
    "Acura": [
        "ILX", "Integra", "MDX", "NSX", "RDX", "RL", "RLX", "RSX", "TL", "TLX", "TSX", "ZDX", "Other"
    ],
    "Alfa Romeo": [
        "4C", "Giulia", "Stelvio", "Tonale", "Other"
    ],
    "Audi": [
        "A3", "A4", "A5", "A6", "A7", "A8", "e-tron", "Q3", "Q4 e-tron", "Q5", "Q7", "Q8",
        "R8", "RS3", "RS5", "RS6", "RS7", "S3", "S4", "S5", "S6", "S7", "S8", "TT", "Other"
    ],
    "BMW": [
        "1 Series", "2 Series", "3 Series", "4 Series", "5 Series", "6 Series", "7 Series", "8 Series",
        "i3", "i4", "i5", "i7", "i8", "iX", "M2", "M3", "M4", "M5", "M6", "M8",
        "X1", "X2", "X3", "X4", "X5", "X6", "X7", "XM", "Z3", "Z4", "Other"
    ],
    "Buick": [
        "Cascada", "Century", "Enclave", "Encore", "Encore GX", "Envision", "Envista",
        "LaCrosse", "LeSabre", "Lucerne", "Regal", "Rendezvous", "Verano", "Other"
    ],
    "Cadillac": [
        "ATS", "CT4", "CT5", "CT6", "CTS", "DeVille", "DTS", "Eldorado", "ELR",
        "Escalade", "Escalade ESV", "LYRIQ", "SRX", "STS", "XLR", "XT4", "XT5", "XT6", "XTS", "Other"
    ],
    "Chevrolet": [
        "Avalanche", "Aveo", "Blazer", "Bolt EUV", "Bolt EV", "Camaro", "Caprice", "Captiva Sport",
        "Cavalier", "Cobalt", "Colorado", "Corvette", "Cruze", "Equinox", "Express",
        "HHR", "Impala", "Malibu", "Monte Carlo", "S-10", "Silverado 1500", "Silverado 2500HD",
        "Silverado 3500HD", "Sonic", "Spark", "SS", "Suburban", "Tahoe", "Trailblazer",
        "Traverse", "Trax", "Uplander", "Venture", "Volt", "Other"
    ],
    "Chrysler": [
        "200", "300", "Aspen", "Crossfire", "Pacifica", "PT Cruiser", "Sebring", "Town & Country", "Voyager", "Other"
    ],
    "Dodge": [
        "Avenger", "Caliber", "Caravan", "Challenger", "Charger", "Dakota", "Dart",
        "Durango", "Grand Caravan", "Hornet", "Intrepid", "Journey", "Magnum", "Neon",
        "Nitro", "Ram 1500", "Ram 2500", "Ram 3500", "Stratus", "Viper", "Other"
    ],
    "Fiat": [
        "124 Spider", "500", "500L", "500X", "500e", "Other"
    ],
    "Ford": [
        "Bronco", "Bronco Sport", "C-Max", "Contour", "Crown Victoria", "E-150", "E-250", "E-350",
        "EcoSport", "Edge", "Escape", "Excursion", "Expedition", "Explorer",
        "F-150", "F-150 Lightning", "F-250", "F-350", "F-450", "Fiesta", "Five Hundred",
        "Flex", "Focus", "Freestar", "Freestyle", "Fusion", "GT", "Maverick",
        "Mustang", "Mustang Mach-E", "Ranger", "Taurus", "Thunderbird", "Transit", "Transit Connect", "Windstar", "Other"
    ],
    "Genesis": [
        "G70", "G80", "G90", "GV60", "GV70", "GV80", "Other"
    ],
    "GMC": [
        "Acadia", "Canyon", "Envoy", "Hummer EV", "Jimmy", "Safari", "Savana",
        "Sierra 1500", "Sierra 2500HD", "Sierra 3500HD", "Sonoma", "Terrain", "Yukon", "Yukon XL", "Other"
    ],
    "Honda": [
        "Accord", "Civic", "Clarity", "CR-V", "CR-Z", "Crosstour", "Element", "Fit",
        "HR-V", "Insight", "Odyssey", "Passport", "Pilot", "Prelude", "Prologue", "Ridgeline", "S2000", "Other"
    ],
    "Hyundai": [
        "Accent", "Azera", "Elantra", "Entourage", "Equus", "Genesis", "Genesis Coupe",
        "Ioniq", "Ioniq 5", "Ioniq 6", "Kona", "Nexo", "Palisade", "Santa Cruz",
        "Santa Fe", "Sonata", "Tiburon", "Tucson", "Veloster", "Venue", "Veracruz", "Other"
    ],
    "Infiniti": [
        "EX35", "FX35", "FX45", "G25", "G35", "G37", "I30", "I35", "JX35",
        "M35", "M37", "M45", "Q40", "Q45", "Q50", "Q60", "Q70",
        "QX30", "QX50", "QX55", "QX56", "QX60", "QX70", "QX80", "Other"
    ],
    "Jaguar": [
        "E-PACE", "F-PACE", "F-TYPE", "I-PACE", "S-Type", "X-Type", "XE", "XF", "XJ", "XK", "Other"
    ],
    "Jeep": [
        "Cherokee", "Commander", "Compass", "Gladiator", "Grand Cherokee", "Grand Cherokee L",
        "Grand Wagoneer", "Liberty", "Patriot", "Renegade", "Wagoneer", "Wrangler", "Other"
    ],
    "Kia": [
        "Amanti", "Borrego", "Cadenza", "Carnival", "EV6", "EV9", "Forte", "K5", "K900",
        "Niro", "Optima", "Rio", "Rondo", "Sedona", "Seltos", "Sorento", "Soul",
        "Spectra", "Sportage", "Stinger", "Telluride", "Other"
    ],
    "Land Rover": [
        "Defender", "Discovery", "Discovery Sport", "Freelander", "LR2", "LR3", "LR4",
        "Range Rover", "Range Rover Evoque", "Range Rover Sport", "Range Rover Velar", "Other"
    ],
    "Lexus": [
        "CT 200h", "ES 300", "ES 330", "ES 350", "GS 300", "GS 350", "GS 430", "GS 460",
        "GX 460", "GX 470", "GX 550", "HS 250h", "IS 250", "IS 300", "IS 350", "IS 500",
        "LC 500", "LS 400", "LS 430", "LS 460", "LS 500", "LX 470", "LX 570", "LX 600",
        "NX 200t", "NX 250", "NX 300", "NX 350", "RC 300", "RC 350", "RC F",
        "RX 300", "RX 330", "RX 350", "RX 450h", "RX 500h", "RZ 450e", "SC 430", "TX", "UX 200", "UX 250h", "Other"
    ],
    "Lincoln": [
        "Aviator", "Blackwood", "Continental", "Corsair", "LS", "Mark LT", "MKC",
        "MKS", "MKT", "MKX", "MKZ", "Nautilus", "Navigator", "Town Car", "Zephyr", "Other"
    ],
    "Mazda": [
        "CX-3", "CX-30", "CX-5", "CX-50", "CX-7", "CX-70", "CX-9", "CX-90",
        "Mazda2", "Mazda3", "Mazda5", "Mazda6", "MX-30", "MX-5 Miata", "Protege", "RX-8", "Tribute", "Other"
    ],
    "Mercedes-Benz": [
        "A-Class", "B-Class", "C-Class", "CL-Class", "CLA-Class", "CLK-Class", "CLS-Class",
        "E-Class", "EQB", "EQE", "EQS", "G-Class", "GL-Class", "GLA-Class", "GLB-Class",
        "GLC-Class", "GLE-Class", "GLK-Class", "GLS-Class", "M-Class", "Metris",
        "R-Class", "S-Class", "SL-Class", "SLC-Class", "SLK-Class", "Sprinter", "Other"
    ],
    "Mercury": [
        "Grand Marquis", "Marauder", "Mariner", "Milan", "Montego", "Monterey", "Mountaineer", "Sable", "Other"
    ],
    "MINI": [
        "Clubman", "Convertible", "Cooper", "Countryman", "Coupe", "Hardtop", "Paceman", "Roadster", "Other"
    ],
    "Mitsubishi": [
        "3000GT", "Diamante", "Eclipse", "Eclipse Cross", "Endeavor", "Galant",
        "Lancer", "Lancer Evolution", "Mirage", "Mirage G4", "Montero", "Montero Sport",
        "Outlander", "Outlander PHEV", "Outlander Sport", "Raider", "Other"
    ],
    "Nissan": [
        "350Z", "370Z", "Altima", "Armada", "ARIYA", "Cube", "Frontier", "GT-R",
        "Juke", "Kicks", "LEAF", "Maxima", "Murano", "NV", "NV200", "Pathfinder",
        "Quest", "Rogue", "Rogue Sport", "Sentra", "Titan", "Titan XD", "Versa", "Xterra", "Z", "Other"
    ],
    "Pontiac": [
        "Aztek", "Bonneville", "Firebird", "G3", "G5", "G6", "G8", "Grand Am",
        "Grand Prix", "GTO", "Montana", "Solstice", "Sunfire", "Torrent", "Vibe", "Other"
    ],
    "Porsche": [
        "718 Boxster", "718 Cayman", "911", "Boxster", "Cayenne", "Cayman", "Macan", "Panamera", "Taycan", "Other"
    ],
    "Ram": [
        "1500", "1500 Classic", "2500", "3500", "C/V", "ProMaster", "ProMaster City", "Other"
    ],
    "Rivian": [
        "R1S", "R1T", "Other"
    ],
    "Saturn": [
        "Astra", "Aura", "Ion", "L-Series", "Outlook", "Relay", "S-Series", "Sky", "Vue", "Other"
    ],
    "Scion": [
        "FR-S", "iA", "iM", "iQ", "tC", "xA", "xB", "xD", "Other"
    ],
    "Subaru": [
        "Ascent", "Baja", "BRZ", "Crosstrek", "Forester", "Impreza", "Legacy", "Outback", "Solterra", "Tribeca", "WRX", "Other"
    ],
    "Suzuki": [
        "Aerio", "Equator", "Forenza", "Grand Vitara", "Kizashi", "Reno", "SX4", "Verona", "XL-7", "Other"
    ],
    "Tesla": [
        "Cybertruck", "Model 3", "Model S", "Model X", "Model Y", "Roadster", "Other"
    ],
    "Toyota": [
        "4Runner", "86", "Avalon", "bZ4X", "C-HR", "Camry", "Celica", "Corolla", "Corolla Cross",
        "Crown", "Echo", "FJ Cruiser", "GR Corolla", "GR Supra", "GR86", "Highlander",
        "Land Cruiser", "Matrix", "Mirai", "MR2 Spyder", "Prius", "Prius c", "Prius Prime", "Prius v",
        "RAV4", "RAV4 Prime", "Sequoia", "Sienna", "Solara", "Tacoma", "Tundra", "Venza", "Yaris", "Other"
    ],
    "Volkswagen": [
        "Arteon", "Atlas", "Atlas Cross Sport", "Beetle", "CC", "Eos", "e-Golf",
        "Golf", "Golf Alltrack", "Golf GTI", "Golf R", "Golf SportWagen", "ID.4", "ID.Buzz",
        "Jetta", "Passat", "Phaeton", "Rabbit", "Routan", "Taos", "Tiguan", "Touareg", "Other"
    ],
    "Volvo": [
        "C30", "C40 Recharge", "C70", "EX30", "EX90", "S40", "S60", "S80", "S90",
        "V50", "V60", "V70", "V90", "XC40", "XC60", "XC70", "XC90", "Other"
    ],
    "Other": [
        "Other"
    ],
}

#Limits for validators
MIN_USERNAME_LENGTH = 3
MAX_USERNAME_LENGTH = 20
MIN_PASSWORD_LENGTH = 10
MIN_YEAR = 1886
MAX_YEAR = 2100
MAX_MILEAGE = 2000000