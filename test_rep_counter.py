#!/usr/bin/env python3
"""
Test script for the rep counting system.
This script tests the RepCounter class with sample knee angle data.
"""

import time
from main_update import RepCounter

def test_rep_counter():
    """Test the rep counter with sample squat data"""
    
    # Create a rep counter instance
    counter = RepCounter()
    
    # Sample knee angles simulating a squat sequence
    # Values represent knee angles in degrees over time
    # Lower values = more bent (down position)
    # Higher values = more straight (up position)
    
    # Simulate 3 complete squats
    test_angles = [
        # Starting position (up)
        170, 170, 170, 170, 170,
        
        # Going down
        160, 150, 140, 130, 120, 110, 100, 95, 90, 85, 80, 75, 70,
        
        # Going up
        75, 80, 85, 90, 95, 100, 110, 120, 130, 140, 150, 160, 170, 175,
        
        # Second rep - going down
        160, 150, 140, 130, 120, 110, 100, 95, 90, 85, 80, 75, 70,
        
        # Second rep - going up
        75, 80, 85, 90, 95, 100, 110, 120, 130, 140, 150, 160, 170, 175,
        
        # Third rep - going down
        160, 150, 140, 130, 120, 110, 100, 95, 90, 85, 80, 75, 70,
        
        # Third rep - going up
        75, 80, 85, 90, 95, 100, 110, 120, 130, 140, 150, 160, 170, 175,
    ]
    
    print("Testing Rep Counter with sample squat data...")
    print(f"Total frames: {len(test_angles)}")
    print(f"Expected reps: 3")
    print("-" * 50)
    
    rep_count = 0
    prompts_sent = 0
    
    for i, angle in enumerate(test_angles):
        # Process the angle
        current_rep_count, stage, should_prompt = counter.count_squat_reps(angle)
        
        # Track prompts
        if should_prompt:
            prompts_sent += 1
            rep_count = current_rep_count
            print(f"Frame {i+1:3d}: Angle {angle:3.0f}° | Stage: {stage:4s} | REP #{rep_count} DETECTED!")
        else:
            print(f"Frame {i+1:3d}: Angle {angle:3.0f}° | Stage: {stage:4s}")
        
        # Small delay to simulate real-time processing
        time.sleep(0.1)
    
    print("-" * 50)
    print(f"Final Results:")
    print(f"Total reps detected: {rep_count}")
    print(f"Prompts sent: {prompts_sent}")
    print(f"Test {'PASSED' if rep_count == 3 else 'FAILED'}")

def test_edge_cases():
    """Test edge cases and boundary conditions"""
    
    print("\n" + "="*60)
    print("Testing Edge Cases...")
    print("="*60)
    
    counter = RepCounter()
    
    # Test 1: No detection (None values)
    print("\nTest 1: No detection")
    for i in range(5):
        rep_count, stage, should_prompt = counter.count_squat_reps(None)
        print(f"Frame {i+1}: Angle None | Stage: {stage} | Prompt: {should_prompt}")
    
    # Test 2: Boundary conditions
    print("\nTest 2: Boundary conditions")
    boundary_angles = [164, 165, 166, 99, 100, 101]  # Around thresholds
    for angle in boundary_angles:
        rep_count, stage, should_prompt = counter.count_squat_reps(angle)
        print(f"Angle {angle:3.0f}° | Stage: {stage:4s} | Prompt: {should_prompt}")
    
    # Test 3: Rapid transitions (should be ignored due to consecutive frame requirement)
    print("\nTest 3: Rapid transitions")
    rapid_angles = [170, 70, 170, 70, 170]  # Rapid up-down-up-down-up
    for i, angle in enumerate(rapid_angles):
        rep_count, stage, should_prompt = counter.count_squat_reps(angle)
        print(f"Frame {i+1}: Angle {angle:3.0f}° | Stage: {stage:4s} | Prompt: {should_prompt}")

if __name__ == "__main__":
    test_rep_counter()
    test_edge_cases()
    
    print("\n" + "="*60)
    print("Test completed!")
    print("="*60)
