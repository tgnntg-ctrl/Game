# KAITO — CHARACTER MOTION & COMBAT PRESENTATION OVERRIDE V9.0 (verbatim user directive, 2026-12-09)

เพิ่มเติมจาก Hero vs Hero System V8.0

เกมต้องไม่ใช้รูปแบบการเคลื่อนไหวและการโจมตีเหมือนกันทุกตัวละคร

สร้าง Data-Driven Character Motion System ที่รองรับ:

- Stationary Attack
- Melee Dash
- Teleport Attack
- Floating Attack
- Jump Attack
- Ranged Projectile
- Multi-Hit Combo
- Charge Attack
- Ground Slam
- Area Attack
- Transformation
- Weapon Manifestation
- Signature Character Pose
- Cinematic Ultimate

กำหนด Motion Profile แยกตาม Character ID และ Skill ID

แต่ละ Profile ต้องกำหนด:

- Animation Frames
- Frame Timing
- Movement Path
- Dash Speed
- Attack Distance
- Windup Duration
- Impact Timing
- Recovery Duration
- Hit Stop
- Screen Shake
- VFX Anchor
- Projectile Origin
- Camera Motion
- Sound Timing
- Return Movement
- Facing Direction

ใช้ Game Engine สร้างการเคลื่อนไหวเพิ่มเติมโดยไม่ต้องสร้าง Sprite Sheet ทุกท่าทาง

รองรับ:

- Tween Movement
- Floating
- Afterimage
- Motion Trail
- Squash and Stretch แบบจำกัด
- Teleport
- Dissolve
- Flash
- Knockback
- Weapon Trail
- Energy Charging
- Camera Zoom
- Slow Motion
- Impact Freeze
- Layered VFX

ตัวละคร Rare สามารถใช้การเคลื่อนไหวเรียบง่าย แต่ต้องมีเอกลักษณ์

ตัวละคร Epic และ Legend ต้องเริ่มมีการเคลื่อนไหวเฉพาะตัวมากขึ้น

ตัวละคร Mystic, Secret และ ZERO ต้องมี Signature Motion และ Ultimate Presentation ที่แตกต่างกันอย่างชัดเจน

ห้ามใช้เพียงการเปลี่ยนสี VFX เพื่อแยกความแตกต่างของตัวละครระดับสูง

ไม่ต้องสร้าง Run, Death, Hit, Guard หรือ Victory Sprite เป็นข้อบังคับ

หากตัวละครใดจำเป็นต้องมีท่าทางเฉพาะ ให้สร้าง Asset Request Manifest ส่งให้ Gemini เฉพาะรายการนั้น

ระบบ Motion ทั้งหมดต้องใช้ได้กับ Player Hero และ AI Enemy Hero

Enemy Difficulty Scaling ต้องแยกจากคุณภาพ Animation และ Rarity

ตัวละครระดับสูงที่ปรากฏในด่านต้นยังสามารถใช้ Signature Animation ได้ แต่ต้องปรับความเสียหายและกลไกให้เหมาะกับระดับด่าน

ป้องกัน Ultimate Cinematic ของหลายตัวละครเล่นซ้อนกันจนบดบังสนามต่อสู้

รองรับ Battle Speed, Skip Cinematic และ Reduced Motion

สร้าง Developer Motion Preview สำหรับทดสอบตัวละครทุกตัว ทุกสกิล และทุก Motion Profile

ดำเนินการจริงและทดสอบในเกม ไม่ใช่เพียงจัดทำแผนงาน
