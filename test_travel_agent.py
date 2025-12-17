#!/usr/bin/env python3
"""
Test script for Eastern Europe Spa & Ski Travel Agent
Validates core functionality without user interaction
"""

import sys
import os

# Add the current directory to the path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from travel_agent import EasternEuropeTravelAgent, Destination


def test_initialization():
    """Test agent initialization"""
    print("Testing agent initialization...")
    agent = EasternEuropeTravelAgent()
    assert len(agent.destinations) > 0, "No destinations loaded"
    print(f"✓ Agent initialized with {len(agent.destinations)} destinations")
    return agent


def test_get_all_destinations(agent):
    """Test getting all destinations"""
    print("\nTesting get_all_destinations...")
    destinations = agent.get_all_destinations()
    assert len(destinations) > 0, "No destinations returned"
    print(f"✓ Retrieved {len(destinations)} destinations")
    
    spa_count = sum(1 for d in destinations if d.destination_type == 'spa')
    ski_count = sum(1 for d in destinations if d.destination_type == 'ski')
    print(f"  - {spa_count} spa destinations")
    print(f"  - {ski_count} ski destinations")


def test_search_by_type(agent):
    """Test type search"""
    print("\nTesting search_by_type...")
    
    spa_results = agent.search_by_type('spa')
    assert len(spa_results) > 0, "No spa destinations found"
    print(f"✓ Found {len(spa_results)} spa destinations")
    for dest in spa_results:
        assert dest.destination_type == 'spa', f"Wrong type: {dest.destination_type}"
    
    ski_results = agent.search_by_type('ski')
    assert len(ski_results) > 0, "No ski destinations found"
    print(f"✓ Found {len(ski_results)} ski destinations")
    for dest in ski_results:
        assert dest.destination_type == 'ski', f"Wrong type: {dest.destination_type}"


def test_search_by_country(agent):
    """Test country search"""
    print("\nTesting search_by_country...")
    
    # Test Romania (should have both spa and ski)
    romania_results = agent.search_by_country("Romania")
    assert len(romania_results) > 0, "No Romanian destinations found"
    print(f"✓ Found {len(romania_results)} destinations in Romania")
    
    # Test case-insensitive
    slovenia_results = agent.search_by_country("slovenia")
    assert len(slovenia_results) > 0, "No Slovenian destinations found"
    print(f"✓ Found {len(slovenia_results)} destinations in Slovenia (case-insensitive)")


def test_search_by_price_range(agent):
    """Test price range search"""
    print("\nTesting search_by_price_range...")
    
    budget = agent.search_by_price_range("€")
    print(f"✓ Found {len(budget)} budget destinations (€)")
    
    moderate = agent.search_by_price_range("€€")
    print(f"✓ Found {len(moderate)} moderate destinations (€€)")
    
    premium = agent.search_by_price_range("€€€")
    print(f"✓ Found {len(premium)} premium destinations (€€€)")
    
    total = len(budget) + len(moderate) + len(premium)
    assert total == len(agent.destinations), "Price range search incomplete"


def test_search_by_feature(agent):
    """Test feature search"""
    print("\nTesting search_by_feature...")
    
    massage = agent.search_by_feature("Massage")
    assert len(massage) > 0, "No destinations with massage found"
    print(f"✓ Found {len(massage)} destinations offering Massage")
    
    ski_slopes = agent.search_by_feature("Ski Slopes")
    assert len(ski_slopes) > 0, "No destinations with ski slopes found"
    print(f"✓ Found {len(ski_slopes)} destinations offering Ski Slopes")
    
    thermal = agent.search_by_feature("thermal")
    assert len(thermal) > 0, "No destinations with thermal found"
    print(f"✓ Found {len(thermal)} destinations offering Thermal treatments (case-insensitive)")


def test_search_by_rating(agent):
    """Test rating search"""
    print("\nTesting search_by_rating...")
    
    high_rated = agent.search_by_rating(4.5)
    assert len(high_rated) > 0, "No highly-rated destinations found"
    print(f"✓ Found {len(high_rated)} destinations with rating >= 4.5")
    for dest in high_rated:
        assert dest.rating >= 4.5, f"Rating {dest.rating} is below threshold"
    
    all_rated = agent.search_by_rating(0.0)
    assert len(all_rated) == len(agent.destinations), "Rating search failed"
    print(f"✓ All {len(all_rated)} destinations have rating >= 0.0")


def test_get_countries(agent):
    """Test getting country list"""
    print("\nTesting get_countries...")
    countries = agent.get_countries()
    assert len(countries) > 0, "No countries found"
    print(f"✓ Found {len(countries)} countries:")
    for country in countries:
        print(f"  - {country}")
    
    # Check that countries are sorted
    assert countries == sorted(countries), "Countries not sorted"
    print("✓ Countries are sorted alphabetically")


def test_get_top_rated(agent):
    """Test getting top-rated destinations"""
    print("\nTesting get_top_rated...")
    
    # Test all destinations
    top_5 = agent.get_top_rated(5)
    assert len(top_5) <= 5, "Too many results returned"
    print(f"✓ Retrieved top {len(top_5)} destinations (all types):")
    
    prev_rating = 5.0
    for i, dest in enumerate(top_5, 1):
        print(f"  {i}. {dest.name} [{dest.destination_type}] - Rating: {dest.rating}")
        assert dest.rating <= prev_rating, "Results not sorted by rating"
        prev_rating = dest.rating
    
    # Test spa only
    top_spa = agent.get_top_rated(3, destination_type='spa')
    print(f"✓ Retrieved top {len(top_spa)} spa destinations")
    for dest in top_spa:
        assert dest.destination_type == 'spa', "Non-spa destination in spa-only results"
    
    # Test ski only
    top_ski = agent.get_top_rated(3, destination_type='ski')
    print(f"✓ Retrieved top {len(top_ski)} ski destinations")
    for dest in top_ski:
        assert dest.destination_type == 'ski', "Non-ski destination in ski-only results"


def test_destination_class():
    """Test Destination class"""
    print("\nTesting Destination class...")
    
    dest = Destination(
        name="Test Destination",
        country="Test Country",
        city="Test City",
        destination_type="spa",
        category="Test Category",
        price_range="€€",
        rating=4.0,
        features=["Feature 1", "Feature 2"],
        description="Test description"
    )
    
    # Test to_dict
    dest_dict = dest.to_dict()
    assert dest_dict['name'] == "Test Destination", "to_dict failed for name"
    assert dest_dict['rating'] == 4.0, "to_dict failed for rating"
    assert dest_dict['destination_type'] == "spa", "to_dict failed for destination_type"
    print("✓ Destination.to_dict() works correctly")
    
    # Test __str__
    dest_str = str(dest)
    assert "Test Destination" in dest_str, "__str__ missing name"
    assert "4.0" in dest_str, "__str__ missing rating"
    assert "Treatments:" in dest_str, "__str__ should show 'Treatments' for spa"
    print("✓ Destination.__str__() works correctly for spa")
    
    # Test ski destination
    ski_dest = Destination(
        name="Test Ski Resort",
        country="Test Country",
        city="Test City",
        destination_type="ski",
        category="Test Ski Category",
        price_range="€€",
        rating=4.5,
        features=["Ski Slopes", "Snowboarding"],
        description="Test ski description"
    )
    
    ski_str = str(ski_dest)
    assert "Facilities:" in ski_str, "__str__ should show 'Facilities' for ski"
    print("✓ Destination.__str__() works correctly for ski")


def run_all_tests():
    """Run all tests"""
    print("="*70)
    print("EASTERN EUROPE SPA & SKI TRAVEL AGENT - TEST SUITE")
    print("="*70)
    
    try:
        # Test Destination class
        test_destination_class()
        
        # Initialize agent
        agent = test_initialization()
        
        # Run functional tests
        test_get_all_destinations(agent)
        test_search_by_type(agent)
        test_search_by_country(agent)
        test_search_by_price_range(agent)
        test_search_by_feature(agent)
        test_search_by_rating(agent)
        test_get_countries(agent)
        test_get_top_rated(agent)
        
        print("\n" + "="*70)
        print("✓ ALL TESTS PASSED!")
        print("="*70)
        return True
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        return False
    except Exception as e:
        print(f"\n✗ UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
