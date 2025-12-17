#!/usr/bin/env python3
"""
Eastern Europe Spa & Ski Travel Agent
A specialized travel agent for spa, wellness and ski destinations in Eastern Europe
"""

import json
from datetime import datetime
from typing import List, Dict, Optional


class Destination:
    """Represents a destination in Eastern Europe"""
    
    def __init__(self, name: str, country: str, city: str, 
                 destination_type: str, category: str, price_range: str, rating: float,
                 features: List[str], description: str):
        self.name = name
        self.country = country
        self.city = city
        self.destination_type = destination_type  # "spa" or "ski"
        self.category = category  # spa_type or ski_type
        self.price_range = price_range
        self.rating = rating
        self.features = features  # treatments for spa, facilities for ski
        self.description = description
    
    def to_dict(self) -> Dict:
        """Convert destination to dictionary"""
        return {
            'name': self.name,
            'country': self.country,
            'city': self.city,
            'destination_type': self.destination_type,
            'category': self.category,
            'price_range': self.price_range,
            'rating': self.rating,
            'features': self.features,
            'description': self.description
        }
    
    def __str__(self) -> str:
        feature_label = "Treatments" if self.destination_type == "spa" else "Facilities"
        return (f"{self.name} - {self.city}, {self.country}\n"
                f"Type: {self.category} | Rating: {self.rating}/5.0 | Price: {self.price_range}\n"
                f"{feature_label}: {', '.join(self.features)}\n"
                f"{self.description}")


class EasternEuropeTravelAgent:
    """Travel agent specialized in Eastern European spa and ski destinations"""
    
    def __init__(self):
        self.destinations = self._load_destinations()
    
    def _load_destinations(self) -> List[Destination]:
        """Load spa and ski destinations database"""
        destinations_data = [
            # Spa destinations
            {
                'name': 'Thermal Hotel Hévíz',
                'country': 'Hungary',
                'city': 'Hévíz',
                'destination_type': 'spa',
                'category': 'Thermal Lake Spa',
                'price_range': '€€€',
                'rating': 4.7,
                'features': ['Thermal Bath', 'Massage', 'Mud Therapy', 'Physiotherapy'],
                'description': 'Located on the world\'s largest thermal lake, offering year-round natural thermal bathing.'
            },
            {
                'name': 'Rogaška Slatina Medical Spa',
                'country': 'Slovenia',
                'city': 'Rogaška Slatina',
                'destination_type': 'spa',
                'category': 'Medical Spa',
                'price_range': '€€',
                'rating': 4.5,
                'features': ['Mineral Water Therapy', 'Medical Treatments', 'Wellness Programs', 'Diet Programs'],
                'description': 'Famous for its unique mineral water with healing properties, perfect for detox and wellness.'
            },
            {
                'name': 'Széchenyi Thermal Bath',
                'country': 'Hungary',
                'city': 'Budapest',
                'destination_type': 'spa',
                'category': 'Historic Thermal Bath',
                'price_range': '€',
                'rating': 4.6,
                'features': ['Thermal Bath', 'Sauna', 'Steam Bath', 'Massage'],
                'description': 'One of Europe\'s largest public thermal baths with 18 pools and beautiful Neo-Baroque architecture.'
            },
            {
                'name': 'Karlovy Vary Spa',
                'country': 'Czech Republic',
                'city': 'Karlovy Vary',
                'destination_type': 'spa',
                'category': 'Traditional Spa Town',
                'price_range': '€€€',
                'rating': 4.8,
                'features': ['Drinking Cure', 'Balneotherapy', 'Spa Procedures', 'Relaxation Programs'],
                'description': 'Historic spa town with 13 hot springs, renowned for traditional spa treatments and wellness.'
            },
            {
                'name': 'Bled Wellness Center',
                'country': 'Slovenia',
                'city': 'Bled',
                'destination_type': 'spa',
                'category': 'Lakeside Wellness',
                'price_range': '€€',
                'rating': 4.6,
                'features': ['Wellness Programs', 'Massage', 'Beauty Treatments', 'Yoga'],
                'description': 'Stunning lakeside location with Alpine views, combining wellness with natural beauty.'
            },
            {
                'name': 'Krynica-Zdrój Spa',
                'country': 'Poland',
                'city': 'Krynica-Zdrój',
                'destination_type': 'spa',
                'category': 'Mountain Spa Resort',
                'price_range': '€€',
                'rating': 4.4,
                'features': ['Mineral Water Therapy', 'Inhalations', 'Balneotherapy', 'Rehabilitation'],
                'description': 'Picturesque mountain spa town known as the Pearl of Polish Spas with healing mineral waters.'
            },
            {
                'name': 'Băile Felix Resort',
                'country': 'Romania',
                'city': 'Băile Felix',
                'destination_type': 'spa',
                'category': 'Thermal Spa Resort',
                'price_range': '€',
                'rating': 4.3,
                'features': ['Thermal Baths', 'Mud Therapy', 'Medical Treatments', 'Swimming'],
                'description': 'Thermal spa resort with lotus-filled thermal lakes and therapeutic mud.'
            },
            # Ski destinations
            {
                'name': 'Poiana Brașov',
                'country': 'Romania',
                'city': 'Brașov',
                'destination_type': 'ski',
                'category': 'Mountain Ski Resort',
                'price_range': '€€',
                'rating': 4.5,
                'features': ['Ski Slopes', 'Snowboarding', 'Ski School', 'Cable Cars', 'Night Skiing'],
                'description': 'Romania\'s premier ski resort in the Carpathian Mountains with 24km of slopes and modern facilities.'
            },
            {
                'name': 'Zakopane Ski Resort',
                'country': 'Poland',
                'city': 'Zakopane',
                'destination_type': 'ski',
                'category': 'Alpine Ski Resort',
                'price_range': '€€',
                'rating': 4.6,
                'features': ['Ski Slopes', 'Ski Jump', 'Cross-country Skiing', 'Snowboarding', 'Après-ski'],
                'description': 'Poland\'s winter capital in the Tatra Mountains, famous for skiing and winter sports culture.'
            },
            {
                'name': 'Vogel Ski Center',
                'country': 'Slovenia',
                'city': 'Bled',
                'destination_type': 'ski',
                'category': 'Lakeside Ski Resort',
                'price_range': '€€',
                'rating': 4.7,
                'features': ['Ski Slopes', 'Snowboarding', 'Freeride', 'Cable Car', 'Panoramic Views'],
                'description': 'Spectacular ski resort above Lake Bled with stunning Alpine panoramas and excellent slopes.'
            },
            {
                'name': 'Bansko Ski Resort',
                'country': 'Bulgaria',
                'city': 'Bansko',
                'destination_type': 'ski',
                'category': 'Modern Ski Resort',
                'price_range': '€',
                'rating': 4.4,
                'features': ['Ski Slopes', 'Snowboarding', 'Ski School', 'Gondola Lift', 'Après-ski'],
                'description': 'Bulgaria\'s top ski destination in the Pirin Mountains with 75km of slopes and vibrant nightlife.'
            },
            {
                'name': 'Špindlerův Mlýn',
                'country': 'Czech Republic',
                'city': 'Špindlerův Mlýn',
                'destination_type': 'ski',
                'category': 'Traditional Ski Resort',
                'price_range': '€€',
                'rating': 4.5,
                'features': ['Ski Slopes', 'Snowboarding', 'Cross-country', 'Snow Park', 'Family Friendly'],
                'description': 'Premier Czech ski resort in the Giant Mountains with diverse slopes for all skill levels.'
            },
            {
                'name': 'Jasná Nízke Tatry',
                'country': 'Slovakia',
                'city': 'Liptovský Mikuláš',
                'destination_type': 'ski',
                'category': 'Large Ski Resort',
                'price_range': '€€€',
                'rating': 4.8,
                'features': ['Ski Slopes', 'Snowboarding', 'Modern Lifts', 'Snow Park', 'Off-piste'],
                'description': 'Slovakia\'s largest ski resort with 49km of slopes, modern infrastructure, and excellent snow conditions.'
            },
            {
                'name': 'Kopaonik',
                'country': 'Serbia',
                'city': 'Kopaonik',
                'destination_type': 'ski',
                'category': 'Mountain Ski Resort',
                'price_range': '€',
                'rating': 4.3,
                'features': ['Ski Slopes', 'Snowboarding', 'Ski School', 'Snow Park', 'Night Skiing'],
                'description': 'Serbia\'s premier ski destination with over 55km of slopes and excellent value for money.'
            }
        ]
        
        return [Destination(**data) for data in destinations_data]
    
    def search_by_country(self, country: str) -> List[Destination]:
        """Search destinations by country"""
        return [d for d in self.destinations 
                if d.country.lower() == country.lower()]
    
    def search_by_type(self, destination_type: str) -> List[Destination]:
        """Search destinations by type (spa or ski)"""
        return [d for d in self.destinations 
                if d.destination_type.lower() == destination_type.lower()]
    
    def search_by_price_range(self, price_range: str) -> List[Destination]:
        """Search destinations by price range"""
        return [d for d in self.destinations 
                if d.price_range == price_range]
    
    def search_by_feature(self, feature: str) -> List[Destination]:
        """Search destinations by available feature"""
        return [d for d in self.destinations 
                if any(feature.lower() in f.lower() for f in d.features)]
    
    def search_by_rating(self, min_rating: float) -> List[Destination]:
        """Search destinations by minimum rating"""
        return [d for d in self.destinations 
                if d.rating >= min_rating]
    
    def get_all_destinations(self) -> List[Destination]:
        """Get all available destinations"""
        return self.destinations
    
    def get_countries(self) -> List[str]:
        """Get list of all available countries"""
        return sorted(list(set(d.country for d in self.destinations)))
    
    def get_top_rated(self, limit: int = 5, destination_type: Optional[str] = None) -> List[Destination]:
        """Get top-rated destinations, optionally filtered by type"""
        destinations = self.destinations
        if destination_type:
            destinations = self.search_by_type(destination_type)
        return sorted(destinations, key=lambda d: d.rating, reverse=True)[:limit]


def display_menu():
    """Display the main menu"""
    print("\n" + "="*70)
    print("  EASTERN EUROPE SPA & SKI TRAVEL AGENT")
    print("  Specialized in Spa, Wellness and Ski Destinations")
    print("="*70)
    print("\nMenu Options:")
    print("1. View all destinations")
    print("2. View spa destinations only")
    print("3. View ski destinations only")
    print("4. Search by country")
    print("5. Search by price range (€, €€, €€€)")
    print("6. Search by feature (treatments/facilities)")
    print("7. Search by minimum rating")
    print("8. View top-rated destinations")
    print("9. View available countries")
    print("10. Exit")
    print("-"*70)


def main():
    """Main application function"""
    agent = EasternEuropeTravelAgent()
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-10): ").strip()
        
        if choice == '1':
            print("\n" + "="*70)
            print("ALL DESTINATIONS IN EASTERN EUROPE")
            print("="*70)
            for i, dest in enumerate(agent.get_all_destinations(), 1):
                print(f"\n{i}. [{dest.destination_type.upper()}] {dest}")
                print("-"*70)
        
        elif choice == '2':
            spa_destinations = agent.search_by_type('spa')
            print("\n" + "="*70)
            print("SPA & WELLNESS DESTINATIONS")
            print("="*70)
            for i, dest in enumerate(spa_destinations, 1):
                print(f"\n{i}. {dest}")
                print("-"*70)
        
        elif choice == '3':
            ski_destinations = agent.search_by_type('ski')
            print("\n" + "="*70)
            print("SKI RESORT DESTINATIONS")
            print("="*70)
            for i, dest in enumerate(ski_destinations, 1):
                print(f"\n{i}. {dest}")
                print("-"*70)
        
        elif choice == '4':
            print("\nAvailable countries:", ", ".join(agent.get_countries()))
            country = input("Enter country name: ").strip()
            results = agent.search_by_country(country)
            print(f"\n{'='*70}")
            print(f"DESTINATIONS IN {country.upper()}")
            print("="*70)
            if results:
                for i, dest in enumerate(results, 1):
                    print(f"\n{i}. [{dest.destination_type.upper()}] {dest}")
                    print("-"*70)
            else:
                print(f"No destinations found in {country}")
        
        elif choice == '5':
            print("\nPrice ranges: € (Budget), €€ (Moderate), €€€ (Premium)")
            price = input("Enter price range (€, €€, or €€€): ").strip()
            results = agent.search_by_price_range(price)
            print(f"\n{'='*70}")
            print(f"DESTINATIONS - PRICE RANGE: {price}")
            print("="*70)
            if results:
                for i, dest in enumerate(results, 1):
                    print(f"\n{i}. [{dest.destination_type.upper()}] {dest}")
                    print("-"*70)
            else:
                print(f"No destinations found in price range {price}")
        
        elif choice == '6':
            feature = input("Enter feature (e.g., Massage, Ski Slopes, Thermal Bath): ").strip()
            results = agent.search_by_feature(feature)
            print(f"\n{'='*70}")
            print(f"DESTINATIONS WITH {feature.upper()}")
            print("="*70)
            if results:
                for i, dest in enumerate(results, 1):
                    print(f"\n{i}. [{dest.destination_type.upper()}] {dest}")
                    print("-"*70)
            else:
                print(f"No destinations found with feature: {feature}")
        
        elif choice == '7':
            try:
                rating = float(input("Enter minimum rating (0-5): ").strip())
                results = agent.search_by_rating(rating)
                print(f"\n{'='*70}")
                print(f"DESTINATIONS WITH RATING >= {rating}")
                print("="*70)
                if results:
                    for i, dest in enumerate(results, 1):
                        print(f"\n{i}. [{dest.destination_type.upper()}] {dest}")
                        print("-"*70)
                else:
                    print(f"No destinations found with rating >= {rating}")
            except ValueError:
                print("Invalid rating. Please enter a number between 0 and 5.")
        
        elif choice == '8':
            print("\nChoose category:")
            print("1. All destinations")
            print("2. Spa destinations only")
            print("3. Ski destinations only")
            cat_choice = input("Enter choice (1-3): ").strip()
            
            dest_type = None
            if cat_choice == '2':
                dest_type = 'spa'
            elif cat_choice == '3':
                dest_type = 'ski'
            
            print("\n" + "="*70)
            if dest_type:
                print(f"TOP-RATED {dest_type.upper()} DESTINATIONS")
            else:
                print("TOP-RATED DESTINATIONS")
            print("="*70)
            for i, dest in enumerate(agent.get_top_rated(destination_type=dest_type), 1):
                print(f"\n{i}. [{dest.destination_type.upper()}] {dest}")
                print("-"*70)
        
        elif choice == '9':
            print("\n" + "="*70)
            print("AVAILABLE COUNTRIES")
            print("="*70)
            for country in agent.get_countries():
                count = len(agent.search_by_country(country))
                spa_count = len([d for d in agent.search_by_country(country) if d.destination_type == 'spa'])
                ski_count = len([d for d in agent.search_by_country(country) if d.destination_type == 'ski'])
                print(f"  • {country} ({count} total: {spa_count} spa, {ski_count} ski)")
        
        elif choice == '10':
            print("\nThank you for using Eastern Europe Spa & Ski Travel Agent!")
            print("Wishing you a relaxing and adventurous experience!")
            break
        
        else:
            print("\nInvalid choice. Please enter a number between 1 and 10.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
