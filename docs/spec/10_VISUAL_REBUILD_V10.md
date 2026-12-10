KAITO PROJECT — VISUAL REBUILD DIRECTIVE V10.0

CRITICAL QUALITY OVERRIDE

ผลงานปัจจุบันยังไม่ตรงกับ Visual Reference และคุณภาพที่กำหนดไว้ใน Master Specification

หยุดเพิ่มฟีเจอร์ใหม่ชั่วคราว

อย่าพยายามรักษาหน้าตาเกมเดิมเพียงเพราะได้เขียนโค้ดไปแล้ว

คุณได้รับอนุญาตให้ Redesign, Refactor หรือ Rebuild ระบบการแสดงผลทั้งหมด หากจำเป็นต่อคุณภาพเกม

รักษาระบบข้อมูลและ Game Logic ที่ทำงานได้จริง แต่ไม่จำเป็นต้องรักษา UI, Layout, Renderer หรือ Visual Implementation เดิม

01 — REFERENCE AUDIT

กลับไปอ่าน Reference Pack, Gameplay References, Master Prompt และข้อกำหนด V5.0–V9.0 ทั้งหมด

ตรวจสอบภาพอ้างอิงทีละหน้าต่างและทีละระบบ

เปรียบเทียบกับเกมปัจจุบันด้วย Screenshot จริง

วิเคราะห์ความแตกต่างด้าน:

- Character Size
- Character Proportion
- Battle Composition
- Background Quality
- UI Density
- Visual Hierarchy
- Color Palette
- Typography
- Panel Design
- Character Cards
- Animation Timing
- Combat Feedback
- VFX Quality
- Summon Presentation
- Game Feel

อย่าตีความ Reference จากข้อความเพียงอย่างเดียว

หากไม่สามารถเปิดไฟล์ Reference ได้ ให้แจ้งทันที

02 — VISUAL MASTER FIRST

ก่อนเขียน UI ใหม่ ให้จัดทำ Visual Master Mockup สำหรับ:

- Main Battle Screen
- Hero Inventory
- Character Details
- Team Formation
- Summon
- Summon Result
- Equipment
- Inventory
- Pets
- Story Map
- Challenges
- Rewards
- Evolution
- Awakening
- Traits
- Settings

เริ่มจาก Main Battle Screen เพียงหน้าเดียวก่อน

สร้างภาพหรือหน้าตัวอย่างที่แสดงสัดส่วนและตำแหน่งองค์ประกอบจริง

รอ Visual Approval ก่อนขยาย Design System ไปยังหน้าต่างอื่น

03 — BATTLE SCENE REBUILD

สร้างสนามต่อสู้แบบ Premium 2D Pixel Art Anime RPG

- Landscape-first layout
- Player Heroes on the left
- AI Enemy Heroes on the right
- Clear 2×2 formation
- Consistent perspective
- Readable character silhouettes
- Detailed pixel art environment
- Proper character scale
- Ground contact shadows
- Layered foreground and background
- Parallax movement
- Ambient particles
- Atmospheric lighting

สนามต่อสู้ต้องเป็นจุดสนใจหลักของหน้าจอ

ห้ามให้ HUD หรือปุ่มจำนวนมากบดบังตัวละคร

ตรวจสอบค่า battleHeight และ Character Scale ปัจจุบัน

กำหนดขนาดจาก Visual Master ที่อนุมัติแล้ว ไม่ใช่จากค่าที่มีอยู่เดิม

04 — REAL CHARACTER ASSETS

ใช้ Approved Pixel Sprite จาก Gemini เป็น Production Asset หลัก

ห้ามใช้ Procedural Canvas Character, Stick Figure หรือ Generic Placeholder เป็นภาพตัวละครจริงในเวอร์ชันส่งมอบ

ตัวละครที่ยังไม่มี Asset ให้ระบุสถานะ PLACEHOLDER อย่างชัดเจนใน Developer Mode

ห้ามสร้างภาพคุณภาพต่ำมาแทนตัวละครที่ยังผลิตไม่เสร็จแล้วอ้างว่าผ่าน Visual QC

รักษา:

- Pixel Density
- Character Proportion
- Weapon Grip
- Frame Alignment
- Ground Pivot
- Facing Direction
- Character Identity

05 — BACKGROUND ART

ห้ามใช้ฉากที่สร้างจากรูปทรงพื้นฐานเพียงอย่างเดียวเป็น Final Background

ใช้ภาพฉากจริงจาก Gemini

รองรับแยก Layer:

1. Sky / Far Background
2. Distant Environment
3. Midground
4. Battle Ground
5. Foreground
6. Lighting
7. Ambient Particles

แต่ละฉากต้องมีบรรยากาศเฉพาะตัว

สร้าง Asset Request สำหรับ Lantern Dojo เป็นฉากแรก

06 — PREMIUM GAME UI

ออกแบบ UI ใหม่ทั้งหมดให้มีคุณภาพระดับเกม Anime RPG

ไม่ใช่ Website Dashboard หรือ Admin Panel

ใช้:

- Textured fantasy panels
- Custom ornamental frames
- Gold metallic accents
- Dark purple and navy surfaces
- Premium character cards
- Custom rarity borders
- Illustrated menu icons
- Layered button states
- Animated highlights
- Consistent typography
- Subtle shadows and depth
- Clear visual hierarchy

ห้ามใช้ Emoji เป็น Production Icon

ห้ามใช้ปุ่ม HTML พื้นฐานที่ไม่มี Art Direction

ใช้ CSS สำหรับ Layout และ Motion ได้ แต่ Final Visual Assets ต้องตรงกับ Visual Master

07 — COMBAT PRESENTATION

สร้าง Motion Profile แยกตามตัวละคร

รองรับ:

- Dash
- Teleport
- Jump
- Floating
- Stationary Casting
- Ground Slam
- Projectile
- Multi-Hit Combo
- Transformation
- Signature Pose

ไม่ต้องสร้าง Run Animation

ซิงค์ Animation, Damage, VFX และ Sound ให้ตรงกับ Impact Frame

เพิ่ม Hit Stop, Screen Shake, Afterimage, Weapon Trail, Impact Flash และ Damage Numbers อย่างเหมาะสม

ตัวละครต้องไม่ดูเหมือนภาพ PNG ที่ถูกลากไปมา

08 — VFX COMPOSITING

แยก Render Layer สำหรับ:

- Background
- Ground Shadow
- Rear VFX
- Character
- Front VFX
- Impact VFX
- Particles
- Damage Numbers
- Cinematic Overlay
- HUD

ตรวจสอบ Alpha, Green Spill, Black Background, Blend Mode และ Frame Bounds

ห้ามมีเศษภาพจากเฟรมข้างเคียง

ห้ามให้เอฟเฟกต์ดูเหมือนสี่เหลี่ยมแปะทับสนาม

ใช้ Additive Blending เฉพาะ Asset ที่เหมาะสม

รักษา Pixel Art Edge ของตัวละคร และใช้การกรองภาพที่เหมาะสมกับ VFX แต่ละประเภท

09 — RARITY PRESENTATION

Rare, Epic, Legend, Mystic, Secret และ ZERO ต้องมีความแตกต่างด้าน Visual Quality และ Presentation

ไม่ใช่เพียงเปลี่ยนสีกรอบหรือเพิ่มขนาดเอฟเฟกต์

ระดับสูงต้องมี Signature Motion, Layered VFX, Unique Cinematic และ Sound Identity ตามความเหมาะสม

ควบคุมความอลังการไม่ให้บดบังสนามตลอดเวลา

10 — SUMMON CINEMATIC REBUILD

สร้าง Summon Presentation Engine แยกจาก Summon Result Logic

รองรับ:

- Energy Gathering
- Portal Opening
- Rarity Reveal
- Silhouette Reveal
- Character Cut-in
- Camera Motion
- Lighting Transition
- Particle Burst
- Character Name Reveal
- Rarity Animation
- Sound Effects
- Skip
- Replay
- Multi-Summon

ผลสุ่มจริงต้องถูกกำหนดก่อนเริ่ม Cinematic

ห้ามแสดงสัญญาณระดับความหายากที่ทำให้ผู้เล่นเข้าใจผิดจากผลจริง

Rare ใช้ Shared Cinematic

Secret และ ZERO ต้องมีเอกลักษณ์เฉพาะตัว

11 — HERO VS HERO

รักษาข้อกำหนด V8.0

ไม่ต้องสร้าง Monster Assets

ใช้ Hero Roster เป็นทั้ง Player และ Enemy

Enemy Difficulty แยกจาก Rarity

สุ่มทีมศัตรูตาม Stage Progression และ Combat Power Budget

รองรับศัตรูทุกระดับตามสมดุลของด่าน

12 — GEMINI ASSET REQUEST

Claude รับผิดชอบระบบและการประกอบเกม

Gemini รับผิดชอบ Visual Assets

หากขาดภาพ ให้สร้าง Asset Request ที่พร้อมส่ง Gemini โดยระบุ:

- Asset ID
- Filename
- Usage
- Visual Description
- Reference
- Resolution
- Aspect Ratio
- Frame Count
- Frame Layout
- Transparency
- Anchor
- Pivot
- Blend Mode
- Render Layer
- Animation Timing
- Generation Prompt
- Acceptance Criteria

อย่าสร้าง Final Art คุณภาพต่ำขึ้นมาทดแทนเพียงเพื่อให้ระบบดูเหมือนเสร็จ

13 — ARCHITECTURE

ตรวจสอบความเหมาะสมของการรวมทุกระบบไว้ใน index.html

หากจำเป็นให้แยก:

- Game Core
- Combat Engine
- Character Database
- Enemy Generator
- Motion Engine
- VFX Engine
- Cinematic Engine
- Asset Manager
- UI Components
- Audio Engine
- Save System
- Developer Tools

ไม่ต้องยึดติดกับ Framework เดิม

เลือก Architecture ตามความเหมาะสมของเกมและข้อจำกัดการส่งมอบ

สร้าง Git Checkpoint หรือ Backup ก่อนเปลี่ยนแปลงขนาดใหญ่

14 — VERTICAL SLICE

ก่อนผลิตระบบเพิ่มเติม ให้สร้าง Vertical Slice คุณภาพสูงที่ประกอบด้วย:

- One complete battle environment
- Brikk approved assets
- Hero vs Hero combat
- Real sprite animation
- Basic Attack
- Skill
- Ultimate
- Crystal Barrier V2
- Premium Battle HUD
- Character Details
- Shared Rare Summon Reveal
- Combat Audio
- Responsive landscape layout

ใช้ Brikk เป็น Production Benchmark

ไม่จำเป็นต้องมีตัวละครครบ 50 ตัวเพื่อพิสูจน์คุณภาพของระบบ

15 — VISUAL ACCEPTANCE GATE

ห้ามประกาศว่างานเสร็จเพียงเพราะโค้ดทำงานได้

ต้องผ่าน:

- Visual QC
- Functional QC
- Animation QC
- VFX QC
- UI/UX QC
- Performance QC
- Gameplay QC

ส่ง Screenshot จริงและ Gameplay Recording หากทำได้

เปรียบเทียบ Before / After กับ Reference

ระบุสิ่งที่ยังไม่ตรงตาม Reference อย่างชัดเจน

ห้ามรายงาน PASS โดยไม่ได้ตรวจสอบจริง

EXECUTION ORDER

1. Backup current project.
2. Audit reference and current implementation.
3. Identify visual gaps.
4. Create Main Battle Visual Master.
5. Prepare Gemini Asset Requests.
6. Rebuild the battle presentation.
7. Integrate Brikk assets.
8. Test actual gameplay.
9. Present evidence for approval.
10. Expand the approved visual system to remaining screens.

STOP FEATURE EXPANSION.

QUALITY FIRST.

Do not preserve poor visual decisions merely because they already exist.
