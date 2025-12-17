#!/usr/bin/env python3
"""
Demo script showing the capabilities of the Eastern Europe Spa & Ski Travel Agent
This script demonstrates various search features without user interaction
"""

from travel_agent import EasternEuropeTravelAgent


def print_separator():
    print("\n" + "="*70 + "\n")


def demo_overview():
    """Show overview of the system"""
    print("="*70)
    print("EASTERN EUROPE SPA & SKI TRAVEL AGENT - DEMONSTRATION")
    print("="*70)
    
    agent = EasternEuropeTravelAgent()
    
    print(f"\nTotal destinations in database: {len(agent.destinations)}")
    spa_count = len(agent.search_by_type('spa'))
    ski_count = len(agent.search_by_type('ski'))
    print(f"  - {spa_count} spa & wellness destinations")
    print(f"  - {ski_count} ski resort destinations")
    print(f"\nCovering {len(agent.get_countries())} countries in Eastern Europe")
    
    return agent


def demo_spa_destinations(agent):
    """Demonstrate spa destinations"""
    print_separator()
    print("SPA & WELLNESS DESTINATIONS")
    print("-" * 70)
    
    spas = agent.search_by_type('spa')
    for spa in spas[:3]:  # Show first 3
        print(f"\n✨ {spa.name} ({spa.city}, {spa.country})")
        print(f"   Rating: {spa.rating}/5.0 | Price: {spa.price_range}")
        print(f"   {spa.description[:80]}...")


def demo_ski_destinations(agent):
    """Demonstrate ski destinations"""
    print_separator()
    print("SKI RESORT DESTINATIONS")
    print("-" * 70)
    
    ski_resorts = agent.search_by_type('ski')
    for resort in ski_resorts[:3]:  # Show first 3
        print(f"\n⛷️  {resort.name} ({resort.city}, {resort.country})")
        print(f"   Rating: {resort.rating}/5.0 | Price: {resort.price_range}")
        print(f"   {resort.description[:80]}...")


def demo_country_search(agent):
    """Demonstrate country-based search"""
    print_separator()
    print("DESTINATIONS IN ROMANIA")
    print("-" * 70)
    
    romania = agent.search_by_country("Romania")
    print(f"\nFound {len(romania)} destinations in Romania:\n")
    for dest in romania:
        print(f"  [{dest.destination_type.upper()}] {dest.name} - {dest.category}")


def demo_price_search(agent):
    """Demonstrate price-based search"""
    print_separator()
    print("BUDGET-FRIENDLY DESTINATIONS (€)")
    print("-" * 70)
    
    budget = agent.search_by_price_range("€")
    print(f"\nFound {len(budget)} budget destinations:\n")
    for dest in budget:
        print(f"  {dest.name} ({dest.country}) - {dest.destination_type}")


def demo_feature_search(agent):
    """Demonstrate feature-based search"""
    print_separator()
    print("SEARCH EXAMPLES")
    print("-" * 70)
    
    # Search for massage
    massage_dest = agent.search_by_feature("Massage")
    print(f"\n🧖 Destinations with Massage: {len(massage_dest)}")
    for dest in massage_dest[:2]:
        print(f"   • {dest.name}")
    
    # Search for ski slopes
    ski_slopes = agent.search_by_feature("Ski Slopes")
    print(f"\n⛷️  Destinations with Ski Slopes: {len(ski_slopes)}")
    for dest in ski_slopes[:2]:
        print(f"   • {dest.name}")
    
    # Search for thermal
    thermal = agent.search_by_feature("Thermal")
    print(f"\n♨️  Destinations with Thermal facilities: {len(thermal)}")
    for dest in thermal[:2]:
        print(f"   • {dest.name}")


def demo_top_rated(agent):
    """Demonstrate top-rated destinations"""
    print_separator()
    print("TOP-RATED DESTINATIONS")
    print("-" * 70)
    
    print("\n🏆 Overall Top 5:")
    for i, dest in enumerate(agent.get_top_rated(5), 1):
        print(f"  {i}. {dest.name} - {dest.rating}/5.0 [{dest.destination_type}]")
    
    print("\n🏆 Top 3 Spa Destinations:")
    for i, dest in enumerate(agent.get_top_rated(3, destination_type='spa'), 1):
        print(f"  {i}. {dest.name} - {dest.rating}/5.0")
    
    print("\n🏆 Top 3 Ski Resorts:")
    for i, dest in enumerate(agent.get_top_rated(3, destination_type='ski'), 1):
        print(f"  {i}. {dest.name} - {dest.rating}/5.0")


def demo_countries(agent):
    """Demonstrate country listing"""
    print_separator()
    print("COUNTRIES COVERED")
    print("-" * 70)
    print()
    
    for country in agent.get_countries():
        dests = agent.search_by_country(country)
        spa_count = len([d for d in dests if d.destination_type == 'spa'])
        ski_count = len([d for d in dests if d.destination_type == 'ski'])
        print(f"  🌍 {country:20} - {spa_count} spa, {ski_count} ski")


def main():
    """Run the complete demonstration"""
    agent = demo_overview()
    demo_spa_destinations(agent)
    demo_ski_destinations(agent)
    demo_country_search(agent)
    demo_price_search(agent)
    demo_feature_search(agent)
    demo_top_rated(agent)
    demo_countries(agent)
    
    print_separator()
    print("DEMONSTRATION COMPLETE")
    print("="*70)
    print("\nRun 'python3 travel_agent.py' for the full interactive experience!")
    print()


if __name__ == "__main__":
    main()
