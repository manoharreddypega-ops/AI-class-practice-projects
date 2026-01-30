import re
import sys

# Handshake Script: verifiying regex logic for basic commands

def test_handshake():
    test_cases = [
        ('driver.get("https://google.com");', 'await page.goto("https://google.com");'),
        ('driver.findElement(By.id("username")).sendKeys("admin");', 'await page.locator("#username").fill("admin");'),
        ('element.click();', 'await element.click();')
    ]

    print("--- Starting Handshake Test ---")
    
    passes = 0
    for java, expected in test_cases:
        # Simplistic regex for handshake only
        converted = java
        
        # Mapping: driver.get -> await page.goto
        converted = re.sub(r'driver\.get\((.*)\)', r'await page.goto(\1)', converted)
        
        # Mapping: driver.findElement(By.id("...")) -> page.locator("#...")
        # Capture the content INSIDE the quotes
        converted = re.sub(r'driver\.findElement\(By\.id\("(.*)"\)\)', r'page.locator("#\1")', converted)
        
        # Mapping: .sendKeys() -> .fill()
        converted = re.sub(r'\.sendKeys\((.*)\)', r'.fill(\1)', converted)
        
        # Mapping: element.click() -> await element.click()
        # Add await if not present (simple check)
        if "await " not in converted and ("click(" in converted or "fill(" in converted or "goto(" in converted):
             converted = "await " + converted

        # Normalize for comparison
        converted = converted.strip()
        
        print(f"Input:    {java}")
        print(f"Output:   {converted}")
        print(f"Expected: {expected}")
        
        if converted == expected:
            print("[PASS]")
            passes += 1
        else:
            print("[FAIL]")
            
    if passes == len(test_cases):
        print("--- Handshake SUCCESS: Core logic is viable ---")
        sys.exit(0)
    else:
        print("--- Handshake FAILED: logic needs refinement ---")
        sys.exit(1)

if __name__ == "__main__":
    test_handshake()
