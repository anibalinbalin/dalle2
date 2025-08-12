#!/usr/bin/env python3
"""
Example usage of DALL-E 2 Generator with various scenarios
"""

import os
from dalle2_generator import DALLE2Generator
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def example_basic_generation():
    """Basic single image generation"""
    print("=== Basic Image Generation ===")
    
    generator = DALLE2Generator()
    
    result = generator.generate_image(
        prompt="A serene Japanese garden with cherry blossoms",
        size="1024x1024",
        enhance_prompt=True,
        style_hints="photorealistic, golden hour lighting"
    )
    
    if "error" not in result:
        print(f"Image generated successfully!")
        print(f"Enhanced prompt: {result['prompt']}")
        print(f"Saved to: {result['images'][0]['local_path']}")
    else:
        print(f"Error: {result['error']}")

def example_batch_generation():
    """Generate multiple images with different prompts"""
    print("\n=== Batch Generation ===")
    
    generator = DALLE2Generator()
    
    prompts = [
        "A futuristic city at sunset with flying cars",
        "A cozy coffee shop on a rainy day",
        "An astronaut playing guitar on Mars"
    ]
    
    results = generator.batch_generate(prompts, size="512x512")
    
    for i, result in enumerate(results):
        if "error" not in result:
            print(f"Prompt {i+1}: {result['original_prompt']}")
            print(f"  Enhanced: {result['prompt']}")
            print(f"  Saved to: {result['images'][0]['local_path']}")

def example_multiple_variations():
    """Generate multiple variations of the same prompt"""
    print("\n=== Multiple Variations ===")
    
    generator = DALLE2Generator()
    
    result = generator.generate_image(
        prompt="A magical forest with glowing mushrooms",
        size="1024x1024",
        n=3,  # Generate 3 variations
        enhance_prompt=True
    )
    
    if "error" not in result:
        print(f"Generated {len(result['images'])} variations")
        for img in result['images']:
            print(f"  - {img['local_path']}")

def example_style_exploration():
    """Explore different artistic styles"""
    print("\n=== Style Exploration ===")
    
    generator = DALLE2Generator()
    
    base_prompt = "A mountain landscape"
    styles = [
        "oil painting, impressionist style",
        "watercolor, minimalist",
        "digital art, cyberpunk aesthetic",
        "pencil sketch, detailed"
    ]
    
    for style in styles:
        print(f"\nStyle: {style}")
        result = generator.generate_image(
            prompt=base_prompt,
            size="512x512",
            enhance_prompt=True,
            style_hints=style
        )
        
        if "error" not in result:
            print(f"  Generated: {result['images'][0]['local_path']}")

def example_cost_efficient():
    """Cost-efficient generation with smaller sizes"""
    print("\n=== Cost-Efficient Generation ===")
    
    generator = DALLE2Generator()
    
    # Use smaller size for testing/prototyping
    result = generator.generate_image(
        prompt="A simple geometric pattern",
        size="256x256",  # Cheapest option
        enhance_prompt=False  # Skip GPT enhancement to save API calls
    )
    
    if "error" not in result:
        print("Small test image generated")
        print(f"Saved to: {result['images'][0]['local_path']}")
        print("Cost: ~$0.016 (256x256 resolution)")

def main():
    """Run all examples"""
    
    # Check for API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("Please set OPENAI_API_KEY environment variable")
        print("You can create a .env file with:")
        print("OPENAI_API_KEY=your-api-key-here")
        return
    
    # Run examples
    try:
        example_basic_generation()
        example_batch_generation()
        example_multiple_variations()
        example_style_exploration()
        example_cost_efficient()
        
        print("\n=== All examples completed! ===")
        print("Check the 'generated_images' folder for results")
        print("Metadata saved in 'generated_images/generation_history.json'")
        
    except Exception as e:
        print(f"Error running examples: {e}")

if __name__ == "__main__":
    main()