# EXTERNAL ART PRODUCTION PIPELINE

> Source directive from the project owner, kept verbatim.

โปรเจกต์นี้มีทีมผลิตกราฟิกแยกต่างหาก ไม่จำเป็นต้องสร้างภาพกราฟิกทั้งหมดด้วยตัวเอง

External Art Production จะรับผิดชอบ:

- Character Sprite
- Character Animation Sheet
- Character Portrait
- Character Splash Art
- Enemy Sprite
- Boss Sprite
- Pet Sprite
- Evolution Form
- Shiny Variant
- Battle Background
- Parallax Layers
- Environment Assets
- UI Frames
- UI Buttons
- UI Icons
- Item Icons
- Skill Icons
- Rarity Frames
- VFX Textures
- VFX Sprite Sheets
- Particle Textures
- Summon Backgrounds
- Cinematic Artwork

หน้าที่หลักของคุณคือพัฒนา Game Logic, Game Engine, UI Implementation, Animation System, Combat Engine, VFX Engine, Cinematic Engine และ Asset Integration

สร้างระบบนำเข้า Asset แบบ Data-Driven ที่สามารถเปลี่ยนหรือเพิ่มภาพได้โดยไม่ต้องแก้ไข Core Game Logic

หากต้องการ Asset เพิ่ม ให้สร้าง Asset Request Manifest โดยระบุ:

1. Asset ID
2. Filename
3. Asset Category
4. Visual Description
5. Resolution
6. Aspect Ratio
7. Frame Count
8. Sprite Layout
9. Background Requirement
10. Transparency Requirement
11. Pivot Point
12. Anchor Point
13. Render Layer
14. Blend Mode
15. Animation Duration
16. Usage Location
17. Image Generation Prompt
18. Priority
19. Acceptance Criteria
20. Asset Status

ให้ส่งรายการ Asset ที่ต้องใช้ในแต่ละ Phase โดยเรียงตามความสำคัญ

ห้ามเสียเวลาสร้างกราฟิกคุณภาพต่ำด้วย CSS หรือ SVG เพื่อใช้แทน Asset จริงใน Production

สามารถใช้ Placeholder ชั่วคราวเพื่อพัฒนาระบบ แต่ต้องสามารถเปลี่ยนเป็น Asset จริงได้ทันที

VFX ให้ใช้ภาพ Texture และ Sprite Sheet ร่วมกับระบบ Particle, Shader, Additive Blending, Tween, Camera Shake, Hit Stop และ Cinematic Timeline

ภาพเอฟเฟกต์เป็นหน้าที่ของทีมผลิตกราฟิก ส่วนการทำให้เอฟเฟกต์เคลื่อนไหวและสัมพันธ์กับ Gameplay เป็นหน้าที่ของ Game Engine

รักษา Character Master และ Asset ที่ผ่านการอนุมัติแล้วทั้งหมด

เริ่มจากสร้าง Vertical Slice ที่มีคุณภาพสูงก่อนขยายไปยังตัวละคร ฉาก และระบบอื่น ๆ

---

## Earlier related directive (Character Asset Pipeline)

Character Asset Production จะดำเนินการแยกโดยทีมผลิตภาพภายนอก ดังนั้นไม่ต้องเสียเวลาสร้างภาพตัวละครใหม่ด้วยตัวเอง ให้เน้นการพัฒนา Game Engine, Gameplay, UI/UX, VFX, Cinematic, Particle System, Motion Graphics และระบบทั้งหมดเป็นหลัก สร้าง Character Asset Pipeline ที่สามารถนำเข้าภาพตัวละครใหม่ได้โดยไม่ต้องแก้ไข Core Game Logic รองรับ Sprite Sheet, Transparent PNG, Character Portrait, Summon Artwork, Evolution Form, Shiny Variant และ Character-Specific VFX กำหนดมาตรฐานขนาดภาพ จำนวนเฟรม Anchor Point, Pivot, Hitbox, Weapon Attachment, VFX Spawn Point และ Naming Convention ให้ชัดเจน หากขาดภาพตัวละคร ให้จัดทำ Asset Request List พร้อมรายละเอียดและ Prompt สำหรับส่งให้ทีมผลิตภาพ ไม่จำเป็นต้องรอภาพตัวละครครบทุกตัวก่อนพัฒนาระบบ ให้ใช้ Asset ที่ได้รับอนุมัติแล้วในการทดสอบ Vertical Slice ห้ามสร้างภาพตัวละครใหม่ทับ Character Master ที่อนุมัติไว้ ให้ใช้เวลาส่วนใหญ่กับความสวยงามของ UI/UX, เอฟเฟกต์ต่อสู้, Cinematic Summon, Rare Reveal และประสบการณ์การเล่นเกม
