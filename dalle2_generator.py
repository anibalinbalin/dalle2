#!/usr/bin/env python3
"""
DALL-E 2 Image Generator with GPT-5 Enhanced Prompting
Integrates OpenAI's DALL-E 2 API with intelligent prompt enhancement
"""

import os
import json
import base64
import requests
from typing import Optional, List, Dict, Any
from datetime import datetime
from pathlib import Path
from openai import OpenAI

class DALLE2Generator:
    """Enhanced DALL-E 2 image generator with GPT-5 prompt optimization"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize with OpenAI API key"""
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key required. Set OPENAI_API_KEY environment variable.")
        
        self.client = OpenAI(api_key=self.api_key)
        self.output_dir = Path("generated_images")
        self.output_dir.mkdir(exist_ok=True)
        
    def enhance_prompt_with_gpt5(self, base_prompt: str, style_hints: Optional[str] = None) -> str:
        """Use GPT-5 to enhance and optimize prompts for DALL-E 2"""
        system_prompt = """You are an expert at crafting DALL-E 2 prompts. 
        Enhance the given prompt to be more descriptive, specific, and visually rich.
        Include details about lighting, composition, style, and mood.
        Keep it under 400 characters for optimal results."""
        
        user_message = f"Base prompt: {base_prompt}"
        if style_hints:
            user_message += f"\nStyle preferences: {style_hints}"
            
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",  # Using GPT-4 as fallback, replace with "gpt-5" when available
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=150,
                temperature=0.7
            )
            enhanced = response.choices[0].message.content.strip()
            print(f"Enhanced prompt: {enhanced}")
            return enhanced
        except Exception as e:
            print(f"Prompt enhancement failed: {e}. Using original prompt.")
            return base_prompt
    
    def generate_image(
        self,
        prompt: str,
        size: str = "1024x1024",
        n: int = 1,
        enhance_prompt: bool = True,
        style_hints: Optional[str] = None,
        response_format: str = "url"
    ) -> Dict[str, Any]:
        """Generate image(s) using DALL-E 2"""
        
        # Validate parameters
        valid_sizes = ["256x256", "512x512", "1024x1024"]
        if size not in valid_sizes:
            raise ValueError(f"Size must be one of {valid_sizes}")
        
        if n < 1 or n > 10:
            raise ValueError("Number of images must be between 1 and 10")
        
        # Enhance prompt if requested
        final_prompt = prompt
        if enhance_prompt:
            final_prompt = self.enhance_prompt_with_gpt5(prompt, style_hints)
        
        try:
            # Generate images
            response = self.client.images.generate(
                model="dall-e-2",
                prompt=final_prompt,
                size=size,
                n=n,
                response_format=response_format
            )
            
            # Process results
            results = {
                "prompt": final_prompt,
                "original_prompt": prompt if enhance_prompt else None,
                "timestamp": datetime.now().isoformat(),
                "images": []
            }
            
            for idx, image_data in enumerate(response.data):
                image_info = {
                    "index": idx,
                    "size": size
                }
                
                if response_format == "url":
                    image_info["url"] = image_data.url
                    # Download and save image
                    saved_path = self._download_image(image_data.url, final_prompt, idx)
                    image_info["local_path"] = str(saved_path)
                else:
                    # Handle base64 format
                    image_info["b64_json"] = image_data.b64_json
                    saved_path = self._save_base64_image(image_data.b64_json, final_prompt, idx)
                    image_info["local_path"] = str(saved_path)
                
                results["images"].append(image_info)
            
            # Save metadata
            self._save_metadata(results)
            
            return results
            
        except Exception as e:
            return {
                "error": str(e),
                "prompt": final_prompt,
                "timestamp": datetime.now().isoformat()
            }
    
    def _download_image(self, url: str, prompt: str, index: int) -> Path:
        """Download and save image from URL"""
        response = requests.get(url)
        response.raise_for_status()
        
        # Create filename from prompt
        safe_prompt = "".join(c for c in prompt[:50] if c.isalnum() or c in " -_").strip()
        filename = f"{safe_prompt}_{index}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = self.output_dir / filename
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"Image saved to: {filepath}")
        return filepath
    
    def _save_base64_image(self, b64_data: str, prompt: str, index: int) -> Path:
        """Save base64 encoded image"""
        image_data = base64.b64decode(b64_data)
        
        safe_prompt = "".join(c for c in prompt[:50] if c.isalnum() or c in " -_").strip()
        filename = f"{safe_prompt}_{index}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = self.output_dir / filename
        
        with open(filepath, 'wb') as f:
            f.write(image_data)
        
        print(f"Image saved to: {filepath}")
        return filepath
    
    def _save_metadata(self, results: Dict[str, Any]):
        """Save generation metadata to JSON"""
        metadata_file = self.output_dir / "generation_history.json"
        
        # Load existing history
        history = []
        if metadata_file.exists():
            with open(metadata_file, 'r') as f:
                history = json.load(f)
        
        # Append new results
        history.append(results)
        
        # Save updated history
        with open(metadata_file, 'w') as f:
            json.dump(history, f, indent=2)
    
    def batch_generate(
        self,
        prompts: List[str],
        size: str = "1024x1024",
        enhance_prompts: bool = True
    ) -> List[Dict[str, Any]]:
        """Generate images for multiple prompts"""
        results = []
        
        for prompt in prompts:
            print(f"\nGenerating for prompt: {prompt}")
            result = self.generate_image(
                prompt=prompt,
                size=size,
                enhance_prompt=enhance_prompts
            )
            results.append(result)
        
        return results
    
    def generate_variations(
        self,
        image_path: str,
        n: int = 1,
        size: str = "1024x1024"
    ) -> Dict[str, Any]:
        """Generate variations of an existing image"""
        with open(image_path, "rb") as image_file:
            response = self.client.images.create_variation(
                image=image_file,
                n=n,
                size=size,
                model="dall-e-2"
            )
        
        results = {
            "source_image": image_path,
            "timestamp": datetime.now().isoformat(),
            "variations": []
        }
        
        for idx, image_data in enumerate(response.data):
            saved_path = self._download_image(image_data.url, f"variation_of_{Path(image_path).stem}", idx)
            results["variations"].append({
                "index": idx,
                "url": image_data.url,
                "local_path": str(saved_path)
            })
        
        return results


def main():
    """Example usage and CLI interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description="DALL-E 2 Image Generator with GPT-5 Enhancement")
    parser.add_argument("prompt", help="Image generation prompt")
    parser.add_argument("--size", default="1024x1024", choices=["256x256", "512x512", "1024x1024"])
    parser.add_argument("--count", type=int, default=1, help="Number of images (1-10)")
    parser.add_argument("--no-enhance", action="store_true", help="Skip GPT-5 prompt enhancement")
    parser.add_argument("--style", help="Style hints for prompt enhancement")
    parser.add_argument("--raw", action="store_true", help="Use raw DALL-E 2 mode (implies --no-enhance --size 1024x1024)")
    parser.add_argument("--api-key", help="OpenAI API key (or set OPENAI_API_KEY env var)")
    
    args = parser.parse_args()
    
    # Handle --raw flag
    if args.raw:
        args.no_enhance = True
        args.size = "1024x1024"
    
    # Initialize generator
    generator = DALLE2Generator(api_key=args.api_key)
    
    # Generate images
    results = generator.generate_image(
        prompt=args.prompt,
        size=args.size,
        n=args.count,
        enhance_prompt=not args.no_enhance,
        style_hints=args.style
    )
    
    # Display results
    if "error" in results:
        print(f"Error: {results['error']}")
    else:
        print(f"\nGenerated {len(results['images'])} image(s)")
        for img in results["images"]:
            print(f"  - Saved to: {img['local_path']}")
            if "url" in img:
                print(f"    URL: {img['url']}")


if __name__ == "__main__":
    main()