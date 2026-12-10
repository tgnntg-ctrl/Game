KAITO — ASSET PROCESSING, SPRITE EXTRACTION & GAME RENDERING MASTER V1.0

1. OBJECTIVE

สร้างระบบนำเข้า ประมวลผล ตัดขอบ จัดตำแหน่ง และแสดงผล Asset ที่ผลิตจากทีมกราฟิกภายนอกอย่างมืออาชีพ

เป้าหมายคือทำให้เกมดูเหมือน Premium Japanese Anime Pixel RPG ที่มีชีวิต ไม่ใช่การนำภาพ PNG หลายภาพมาวางซ้อนกันบนหน้าเว็บไซต์

หากระบบแสดงผลเดิมไม่สามารถรองรับมาตรฐานนี้ได้ ให้ปรับปรุงหรือสร้าง Rendering Architecture ใหม่ตามความเหมาะสม

2. ASSET IMPORT PIPELINE

สร้างระบบประมวลผล Asset แบบทำซ้ำได้

RAW ASSET
→ Inspect
→ Background Removal
→ Frame Segmentation
→ Alpha Cleanup
→ Edge Cleanup
→ Pivot Alignment
→ Scale Normalization
→ Texture Atlas
→ Technical QC
→ Visual QC
→ Approved Game Asset

เก็บไฟล์ RAW ต้นฉบับไว้เสมอ

ห้ามแก้ไขทับต้นฉบับ

ห้ามนำภาพ RAW ที่ยังไม่ผ่านการประมวลผลไปใช้เป็น Production Asset

3. BACKGROUND REMOVAL

รองรับ:

- Transparent PNG
- Pure Green Chroma Key #00FF00
- Pure Magenta Chroma Key เมื่อระบุ
- Black Background สำหรับ Additive VFX เท่านั้น
- Explicit Alpha Mask

ตรวจสอบประเภทพื้นหลังก่อนประมวลผล

ห้ามลบสีเขียวหรือสีดำทั้งหมดแบบไม่ตรวจสอบ เพราะอาจทำให้เครื่องแต่งกาย อาวุธ และรายละเอียดตัวละครหายไป

ใช้ Background Mask, Connected Components, Edge-aware Segmentation และ Flood Fill ตามความเหมาะสม

หากสีพื้นหลังซ้ำกับสีตัวละครจนแยกไม่ได้ ให้ส่งกลับไปแก้ไข Asset ต้นฉบับ

ห้ามใช้การเดาแล้วทำลายรายละเอียดตัวละคร

4. ALPHA CLEANUP & EDGE DECONTAMINATION

หลังลบพื้นหลังต้องตรวจสอบ:

- Green Fringe
- White Halo
- Black Halo
- Color Spill
- Stray Pixels
- Transparent Noise
- Unwanted Semi-transparent Pixels
- Background Residue

กำจัดสีพื้นหลังที่ติดตามขอบตัวละครอย่างระมัดระวัง

รักษาพิกเซลบริเวณเส้นผม ใบหน้า มือ อาวุธ และเครื่องแต่งกาย

ห้ามใช้ Erosion หรือ Blur ทั้งภาพจนรายละเอียด Pixel Art หาย

รักษาขอบพิกเซลให้คมชัด

รองรับ Straight Alpha หรือ Premultiplied Alpha ให้ตรงกับ Rendering Engine

ห้ามให้เกิดขอบดำจาก Alpha Mode ที่ไม่ตรงกัน

5. SPRITE SHEET SEGMENTATION

อ่านข้อมูลจาก Asset Manifest ก่อนตัดเฟรม

รองรับ:

- Horizontal Sprite Sheet
- Vertical Sprite Sheet
- Grid Sprite Sheet
- Individual Frame PNG
- Texture Atlas

ข้อมูลที่ต้องรองรับ:

- Frame Count
- Rows
- Columns
- Cell Width
- Cell Height
- Margin
- Spacing
- Frame Order
- Pivot
- Anchor
- Trim Rectangle
- Original Frame Size

ห้ามใช้ Auto Crop ตาม Bounding Box ของตัวละครแต่ละเฟรมโดยไม่มี Offset Metadata

ห้ามตัดภาพโดยให้พิกเซลของเฟรมข้างเคียงติดเข้ามา

ห้ามตัดอาวุธ เส้นผม มือ เท้า หรือส่วนประกอบตัวละคร

ตรวจสอบว่าทุกเฟรมมีตัวละครครบถ้วน

หากจำนวนเฟรมไม่ตรง ให้ Reject Asset

6. FRAME ISOLATION

แต่ละเฟรมต้องถูกแยกออกจากกันอย่างสมบูรณ์

ตรวจสอบ Connected Components และ Frame Boundaries

ห้ามมี:

- อาวุธจากเฟรมข้างเคียง
- เศษตัวละครจากเฟรมอื่น
- เอฟเฟกต์ที่ไม่ได้ระบุ
- ตัวอักษร
- หมายเลขเฟรม
- เส้นแบ่งช่อง
- ลายน้ำ
- เศษพื้นหลัง
- เงาจากตัวละครอื่น

หากพบส่วนประกอบข้าม Frame Boundary ให้หยุดการนำเข้าและแจ้ง Asset ID

ห้ามแก้ไขด้วยการตัดทิ้งโดยไม่ตรวจสอบว่าส่วนนั้นเป็นส่วนของตัวละครหรือไม่

7. VFX ISOLATION

Character Sprite และ Combat VFX ต้องเป็นคนละ Asset

แยก:

- Character Body
- Weapon
- Weapon Trail
- Aura
- Projectile
- Impact
- Ground Effect
- Shockwave
- Particle
- Glow
- Distortion Mask
- Cinematic Overlay

ห้ามนำ Sprite ที่มีเอฟเฟกต์จากสกิลอื่นติดมาปนกับ Idle หรือ Basic Attack

ห้ามให้เอฟเฟกต์ไฟ สายฟ้า ลม หรือพลังงานที่ไม่ได้เป็นส่วนหนึ่งของ Character Master ติดค้างอยู่ในทุกเฟรม

หากเป็นเอฟเฟกต์ที่ตั้งใจให้ติดกับตัวละคร เช่น พลังจากแกนกลาง ให้ระบุเป็น Permanent Character Detail หรือ Attached VFX อย่างชัดเจน

8. PIVOT & ANCHOR SYSTEM

สร้างระบบ Anchor สำหรับตัวละครทุกตัว

รองรับ:

- Root Anchor
- Foot Anchor
- Body Center
- Head Anchor
- Left Hand
- Right Hand
- Weapon Origin
- Weapon Tip
- Cast Origin
- Projectile Origin
- Hit Center
- Aura Center
- Ground Effect Origin

ตำแหน่ง VFX ต้องอ้างอิง Anchor จริง

ห้ามวางเอฟเฟกต์ด้วยตำแหน่งหน้าจอแบบ Hardcoded

เมื่อ Sprite เคลื่อนที่ เปลี่ยนขนาด หรือกลับด้าน Anchor ต้องเปลี่ยนตามอย่างถูกต้อง

9. FRAME ALIGNMENT

กำหนด Logical Canvas และ Ground Baseline ของตัวละครแต่ละตัว

ทุกเฟรมต้องรักษาตำแหน่ง Root และ Ground Baseline ที่สอดคล้องกัน

อนุญาตให้เท้าลอยจากพื้นเมื่อเป็นท่ากระโดดหรือโจมตีกลางอากาศที่ตั้งใจไว้

ห้ามบังคับให้ทุกเฟรมติดพื้นหาก Animation ต้องมีการยกตัว

ห้ามให้ตัวละครสั่นหรือเปลี่ยนขนาดโดยไม่ได้ตั้งใจ

หาก Trim Transparent Padding ให้บันทึก Offset เพื่อคืนตำแหน่งเดิมขณะ Render

10. CHARACTER SCALE NORMALIZATION

ใช้ Kaito Pixel Sprite Master ที่ได้รับอนุมัติเป็นมาตรฐานอ้างอิง

กำหนด:

- World Units
- Pixels Per Unit
- Reference Character Height
- Ground Position
- Camera Distance
- Pixel Density

ตัวละครมนุษย์ที่มีสัดส่วนใกล้กันควรมีขนาดสัมพันธ์กัน

ตัวละครหุ่นยนต์ สัตว์ประหลาด หรือบอสสามารถมีขนาดแตกต่างได้ตาม Character Specification

ห้าม Resize ทุกตัวให้สูงเท่ากันโดยไม่คำนึงถึงประเภทตัวละคร

ห้ามยืดภาพผิดสัดส่วน

11. PIXEL PERFECT RENDERING

ใช้ Nearest-neighbor Filtering สำหรับ Pixel Art Gameplay Sprite

รักษา Pixel Grid

หลีกเลี่ยงการ Scale แบบ Fractional ที่ทำให้พิกเซลบิดเบี้ยว

รองรับ Logical Resolution และ Responsive Viewport

ห้ามทำให้ Sprite เบลอจาก Bilinear Filtering โดยไม่ตั้งใจ

Anime Portrait, Cinematic Art และ Soft VFX สามารถใช้ Linear Filtering ตามประเภท Asset

แยก Texture Filtering Policy ตาม Asset Category

12. TEXTURE ATLAS

สร้าง Texture Atlas สำหรับ Sprite และ VFX

รองรับ:

- Trimmed Frame
- Original Source Size
- Frame Offset
- Pivot Metadata
- Atlas Padding
- Edge Extrusion

กำหนด Padding และ Extrusion ให้เหมาะสมกับ Texture Filtering และ Mipmap

ป้องกัน Texture Bleeding จากภาพข้างเคียง

ห้ามให้สีหรือเอฟเฟกต์ของตัวละครอื่นติดตามขอบ Sprite เมื่อแสดงผล

13. RENDER LAYER ARCHITECTURE

แยก Render Layers:

00 Far Background
01 Background Parallax
02 Midground
03 Battlefield Ground
04 Ground VFX
05 Contact Shadows
06 Rear Aura
07 Rear Combat VFX
08 Character Sprites
09 Attached Weapon VFX
10 Front Combat VFX
11 Projectiles
12 Impact Effects
13 Foreground
14 Atmospheric Particles
15 Screen Effects
16 Damage Numbers
17 HUD
18 Modal UI
19 Cinematic Overlay

ลำดับจริงสามารถปรับตาม Rendering Engine และประเภทสกิล

ต้องรองรับ Depth Sorting และ Dynamic Z-order

ห้ามให้ทุกองค์ประกอบแสดงผลอยู่ใน Layer เดียวกัน

14. CONTACT SHADOW SYSTEM

สร้าง Dynamic Contact Shadow แยกจาก Character Sprite

เงาต้องสัมพันธ์กับ:

- ตำแหน่งตัวละคร
- ความสูงจากพื้น
- ขนาดตัวละคร
- ท่ากระโดด
- การพุ่งโจมตี
- การเคลื่อนที่

เมื่อกระโดดสูง เงาควรเล็กลงหรือจางลงตาม Art Direction

ห้ามใช้เงาที่ติดมากับภาพต้นฉบับโดยไม่จำเป็น

ตัวละครต้องดูยืนอยู่บนพื้นสนามจริง

15. ENVIRONMENTAL INTEGRATION

ทำให้ตัวละครและฉากดูอยู่ในโลกเดียวกัน

รองรับ:

- Ambient Lighting
- Directional Lighting Overlay
- Color Grading
- Environmental Tint
- Fog
- Atmospheric Particles
- Foreground Occlusion
- Ground Dust
- Weather Effects
- Parallax Movement

ห้ามเปลี่ยนสีตัวละครจนเสีย Character Identity

ห้ามใช้ Filter หนักจน Pixel Art เบลอ

ตัวละครต้องไม่ดูเหมือนสติกเกอร์ลอยอยู่บนฉาก

16. COMBAT MOVEMENT

ใช้ Minimal Sprite Animation ร่วมกับ Engine-based Motion

รองรับ:

- Idle Breathing
- Anticipation
- Dash
- Lunge
- Recoil
- Knockback
- Jump
- Landing
- Return to Position
- Hit Reaction
- Recovery

ไม่จำเป็นต้องสร้าง Sprite วิ่งจำนวนมากหากสามารถใช้ Dash และ Tween ได้อย่างเป็นธรรมชาติ

ห้ามเลื่อนตัวละครไปมาเหมือนภาพนิ่งโดยไม่มีท่าทางประกอบ

17. COMBAT VFX COMPOSITION

ประกอบเอฟเฟกต์จากหลาย Layer ตาม Character Identity

ตัวอย่าง Sword Attack:

1. Character Anticipation
2. Weapon Charge
3. Dash Movement
4. Rear Afterimage
5. Sword Trail
6. Impact Flash
7. Hit Stop
8. Shockwave
9. Impact Particles
10. Enemy Hit Reaction
11. Residual Energy
12. Return to Idle

ทุกองค์ประกอบต้องสัมพันธ์กับตำแหน่งและจังหวะโจมตี

ห้ามแสดงเอฟเฟกต์ก่อนอาวุธถึงจุดโจมตีโดยไม่มีเหตุผล

ห้ามปล่อยเอฟเฟกต์ค้างหลังสกิลจบ

18. RARITY VISUAL PROGRESSION

Rare:
Clean impact, simple trails, readable motion.

Epic:
Layered VFX, afterimages, signature attack motion.

Legend:
Unique weapon effects, ultimate cut-in, dynamic lighting.

Mystic:
Animated aura, multi-stage effects, environmental reaction.

Secret:
Exclusive cinematic, distortion, advanced compositing.

ZERO:
Exclusive battlefield transformation, multi-stage cinematic, unique visual language.

เพิ่มความซับซ้อนตามระดับโดยไม่ลดคุณภาพพื้นฐานของตัวละครระดับต่ำ

ห้ามใช้เอฟเฟกต์เดียวกันทุกระดับแล้วเปลี่ยนเพียงสีหรือขนาด

19. VFX BLEND MODES

รองรับ:

- Normal Alpha
- Additive
- Screen
- Multiply
- Distortion Mask

กำหนด Blend Mode ราย Asset

ห้ามใช้ Additive กับตัวละครทั้งหมด

ห้ามแสดงพื้นหลังดำของ VFX เป็นสี่เหลี่ยมบนสนาม

ตรวจสอบขอบ Alpha และความสว่างบนฉากมืดและฉากสว่าง

20. CAMERA & GAME FEEL

รองรับ:

- Camera Shake
- Camera Punch
- Cinematic Zoom
- Hit Stop
- Screen Flash
- Slow Motion
- Impact Freeze
- Boss Entrance
- Ultimate Cut-in

ใช้ตามความเหมาะสมของสกิลและระดับ Rarity

ไม่ทำให้ HUD สั่นตามสนามโดยไม่จำเป็น

รองรับ Reduced Motion และการปิด Screen Shake

21. CINEMATIC TRANSITIONS

ห้ามแสดง Cinematic ด้วยการนำภาพนิ่งมาแปะเต็มหน้าจอแล้วหายไปทันที

ใช้:

- Layered Reveal
- Mask Transition
- Character Silhouette
- Animated Background
- Light Sweep
- Particle Reveal
- Depth Movement
- Camera Motion
- Character-specific Symbol
- Smooth Fade
- Sound Synchronization

รองรับ Ultimate Cinematic และ Summon Cinematic ที่แตกต่างกันตามตัวละคร

ผล Gameplay และผลสุ่มต้องไม่ขึ้นกับการเล่น Animation

22. PERFORMANCE

ใช้ Rendering Engine ที่เหมาะสมกับเกม 2D

พิจารณา WebGL, Canvas หรือ Game Framework ตาม Architecture จริง

รองรับ:

- Object Pooling
- Sprite Batching
- Texture Atlas
- Particle Budget
- Effect Culling
- Lazy Loading
- Asset Preloading
- Memory Management
- Adaptive Effect Quality

ห้ามสร้าง DOM Element จำนวนมากสำหรับ Particle ทุกตัวโดยไม่ประเมินประสิทธิภาพ

ตั้งเป้า 60 FPS บนอุปกรณ์ที่รองรับ และมีโหมดลดเอฟเฟกต์สำหรับอุปกรณ์ประสิทธิภาพต่ำ

23. ASSET PROCESSING TOOL

สร้าง Developer Tool สำหรับ:

- Import Image
- Detect Background
- Remove Background
- Preview Alpha
- Detect Frame Grid
- Adjust Crop
- Adjust Frame Spacing
- Adjust Pivot
- Adjust Anchor
- Preview Animation
- Preview Contact Shadow
- Preview Blend Mode
- Preview VFX Layers
- Detect Texture Bleeding
- Export Processed PNG
- Export Texture Atlas
- Export Metadata
- Generate QC Report

สามารถตรวจสอบภาพก่อนนำเข้าเกมจริง

24. TECHNICAL QC

ตรวจสอบด้วยเครื่องมือจริง:

- File Integrity
- Image Dimensions
- Frame Count
- Frame Boundaries
- Alpha Channel
- Background Residue
- Edge Color Spill
- Clipped Elements
- Empty Frames
- Duplicate Frames
- Cross-frame Contamination
- Pivot Consistency
- Frame Offset
- Texture Bleeding
- Atlas Padding
- Memory Usage

รายงาน PASS / FAIL / NOT RUN ตามผลจริง

ห้ามอ้างว่า PASS หากยังไม่ได้ทดสอบ

25. VISUAL QC

ทดสอบ Sprite บน:

- พื้นหลังสีขาว
- พื้นหลังสีดำ
- พื้นหลังสีเทา
- ฉากต่อสู้กลางวัน
- ฉากต่อสู้กลางคืน
- ฉากที่มี VFX หลายตัวพร้อมกัน

ตรวจสอบว่าตัวละครไม่มีขอบสีเขียว ขอบดำ ขอบขาว หรือเศษภาพอื่นติดมา

ตรวจสอบ Animation ที่ความเร็ว 0.25x, 1x และ 2x

ตรวจสอบทุกเฟรมและตำแหน่งอาวุธ

ตรวจสอบว่าตัวละครดูเป็นส่วนหนึ่งของสนาม ไม่ใช่ภาพแปะ

26. ASSET STATUS

กำหนดสถานะ:

RAW
PROCESSING
TECHNICAL_QC
VISUAL_QC
NEEDS_REVISION
REJECTED
APPROVED
INTEGRATED

Production Build ต้องใช้เฉพาะ Asset ที่ผ่านการอนุมัติ หรือ Placeholder ที่ระบุสถานะชัดเจน

ห้ามนำ Asset ที่ REJECTED กลับมาใช้โดยอัตโนมัติ

27. ACCEPTANCE CRITERIA

- ไม่มีพื้นหลังติด Sprite
- ไม่มีขอบ Chroma Key
- ไม่มีเศษภาพจากเฟรมอื่น
- ไม่มี VFX ผิดตัวละคร
- ไม่มี Texture Bleeding
- ไม่มีตัวละครสั่นจากการ Crop
- ไม่มีการเปลี่ยนขนาดโดยไม่ตั้งใจ
- ไม่มีอาวุธถูกตัด
- ไม่มีภาพสี่เหลี่ยมลอยบนสนาม
- ตัวละครมี Contact Shadow
- VFX เกิดจาก Anchor ที่ถูกต้อง
- Animation และ Combat Event สัมพันธ์กัน
- ฉาก ตัวละคร และเอฟเฟกต์ดูเป็นโลกเดียวกัน
- Cinematic มีการเคลื่อนไหวและการประกอบ Layer
- ระดับความหายากมี Visual Identity แตกต่างกัน

FINAL EXECUTION DIRECTIVE

ตรวจสอบระบบ Asset Pipeline และ Rendering เดิมก่อน

สร้าง Git Checkpoint และสำรองข้อมูล

หากระบบเดิมไม่เหมาะสม ให้ Refactor หรือ Rebuild ตามความจำเป็น

สร้างระบบประมวลผล Asset แบบทำซ้ำได้ เพื่อรองรับตัวละครทั้ง 50 ตัว รวมถึง Evolution, Shiny, Enemy, Boss และ Pet ในอนาคต

เริ่มจาก Kaito Vertical Slice

ทดสอบการนำเข้า Sprite, Idle, Attack, Skill, Ultimate, Contact Shadow, VFX Compositing และ Battlefield Integration จริง

ส่ง Screenshot, Animation Preview, QC Report และ Performance Report

อย่าหยุดเพียงการวางแผน ให้ดำเนินการพัฒนาและทดสอบจริงตามขอบเขตที่เข้าถึงได้
