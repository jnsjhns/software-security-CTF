# Hidden Evidence - Creation and Design Decisions

**Category:** Forensics  
**Difficulty:** Easy  
**Challenge file:** `evidence.png`  
**Generation tool:** Python 3 with Pillow

## 1. Goal

I wanted to create a simple forensic challenge that introduces beginners to image metadata. The player should learn that an image can contain information that is not visible when opening it. The challenge should also be easy to distribute through a CTF platform and solve using command-line tools.

## 2. Design Process

1. **Choose the artifact:** I selected a PNG image because it is widely supported and can contain textual metadata. Unlike a running application, a single image file does not require a server, Docker, or a specific operating system.
2. **Create a believable scenario:** The image looks like a fictional internal security record recovered from an employee laptop. I used a case ID, status, source, and investigation notes to make it look more realistic than a blank image. The report contains no real personal information.
3. **Hide the flag:** I used Pillow's `PngImagePlugin.PngInfo` to store the flag in the PNG `Comment` text field. The flag is not displayed in the image itself.

## 3. Intended Solution and Difficulty

The participant receives only `evidence.png`, examines its metadata with a tool such as ExifTool, and finds the flag in the `Comment` field.

The **Easy** rating because it uses basic knowledge, one main technique, and a relatively obvious investigation path. The estimated solving time is **5–15 minutes**.