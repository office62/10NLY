# 10NLY

## Eastern Europe Spa & Ski Travel Agent

A specialized travel agent application for discovering spa, wellness, and ski destinations in Eastern Europe.

### Features

- **Comprehensive Database**: Curated selection of premium spa and ski destinations across Eastern Europe
- **Dual Focus**: Both spa/wellness and ski resort destinations in one application
- **Multiple Search Options**: Search by country, destination type (spa/ski), price range, features, or rating
- **Detailed Information**: Each destination includes location, type, features/treatments, ratings, and descriptions
- **Interactive CLI**: User-friendly command-line interface for easy navigation

### Destinations Covered

The travel agent features destinations in 8 Eastern European countries:
- 🇭🇺 Hungary (Budapest, Hévíz)
- 🇸🇮 Slovenia (Bled, Rogaška Slatina)
- 🇨🇿 Czech Republic (Karlovy Vary, Špindlerův Mlýn)
- 🇵🇱 Poland (Krynica-Zdrój, Zakopane)
- 🇷🇴 Romania (Băile Felix, Brașov)
- 🇧🇬 Bulgaria (Bansko)
- 🇸🇰 Slovakia (Liptovský Mikuláš)
- 🇷🇸 Serbia (Kopaonik)

**7 Spa Destinations** | **7 Ski Resorts** | **14 Total Destinations**

### Installation

No external dependencies required! Only Python 3.6+ is needed.

```bash
# Clone the repository
git clone https://github.com/office62/10NLY.git
cd 10NLY

# Run the application
python3 travel_agent.py
```

### Usage

Run the interactive travel agent:

```bash
python3 travel_agent.py
```

Available options:
1. View all destinations (spa and ski combined)
2. View spa destinations only
3. View ski destinations only
4. Search by country
5. Search by price range (€, €€, €€€)
6. Search by feature (treatments for spa, facilities for ski)
7. Search by minimum rating
8. View top-rated destinations (with category filter)
9. View available countries
10. Exit

### Spa Types Available

- **Thermal Lake Spa**: Natural thermal water experiences
- **Medical Spa**: Health-focused treatments and therapies
- **Historic Thermal Bath**: Traditional bathing establishments
- **Traditional Spa Town**: Classic European spa resorts
- **Lakeside Wellness**: Scenic wellness centers
- **Mountain Spa Resort**: Alpine spa retreats
- **Thermal Spa Resort**: Modern thermal facilities

### Ski Resort Types Available

- **Mountain Ski Resort**: Traditional mountain skiing
- **Alpine Ski Resort**: High-altitude Alpine skiing
- **Lakeside Ski Resort**: Skiing with lake views
- **Modern Ski Resort**: Contemporary facilities
- **Traditional Ski Resort**: Classic ski resort experience
- **Large Ski Resort**: Extensive slope systems

### Example Searches

Search for all spa destinations:
```
Menu Option 2
```

Search for ski resorts:
```
Menu Option 3
```

Find thermal baths:
```
Menu Option 6 → Enter "Thermal Bath"
```

Find ski slopes:
```
Menu Option 6 → Enter "Ski Slopes"
```

Discover budget-friendly options:
```
Menu Option 5 → Enter "€"
```

View top-rated spa destinations:
```
Menu Option 8 → Choose Option 2
```

### Development

To extend the database, edit the `_load_destinations()` method in `travel_agent.py` and add new `Destination` objects with:
- name: Resort/spa name
- country: Eastern European country
- city: Location
- destination_type: 'spa' or 'ski'
- category: Type of facility
- price_range: € (budget), €€ (moderate), €€€ (premium)
- rating: Rating from 0-5
- features: List of available treatments (spa) or facilities (ski)
- description: Brief description

### Testing

Run the test suite to validate functionality:

```bash
python3 test_travel_agent.py
```

The test suite validates:
- Destination class functionality
- Agent initialization
- All search methods (by type, country, price, feature, rating)
- Top-rated destination retrieval
- Country listing

### License

This project is open source and available for spa enthusiasts, skiers, and travelers.