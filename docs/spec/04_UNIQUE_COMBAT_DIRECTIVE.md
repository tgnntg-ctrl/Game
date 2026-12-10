# KAITO — UNIQUE CHARACTER COMBAT SYSTEM DIRECTIVE

> Source directive from the project owner, kept verbatim. Delivered together with the report request in `05_REPORT_REQUEST.md`.

ตัวละครทั้ง 50 ตัวต้องมีระบบการต่อสู้ที่แตกต่างกันจริง ไม่ใช่เพียงเปลี่ยนชื่อ สี เอฟเฟกต์ และค่าดาเมจ

สร้าง Data-Driven Character Combat System ที่รองรับ:

- Unique Basic Attack
- Unique Passive
- Unique Active Skill
- Unique Ultimate
- Unique Targeting Logic
- Unique Energy Mechanic
- Unique Status Effects
- Unique Animation Timeline
- Unique VFX Composition
- Unique Sound Profile
- Unique Summon Cinematic
- Unique Evolution

COMBAT MECHANICS LIBRARY

รองรับกลไก:

- Dash Attack
- Multi-hit Attack
- Projectile
- Piercing Projectile
- Ricochet
- Area Damage
- Damage Over Time
- Burn
- Freeze
- Poison
- Bleeding
- Shield
- Counterattack
- Healing
- Lifesteal
- Summoning
- Clone
- Gravity Field
- Time Slow
- Cooldown Manipulation
- Energy Drain
- Armor Break
- Mark Detonation
- Chain Explosion
- Delayed Impact
- Stack-based Damage
- Transformation
- Execute
- Team Buff
- Enemy Debuff

ให้เลือกและผสมกลไกตาม Character Identity

RARITY VISUAL SYSTEM

Rare:

Simple but polished attack effects.

Epic:

Layered effects and signature skill animation.

Legend:

Exclusive ultimate cut-in, weapon trails and stronger impact presentation.

Mystic:

Animated aura, multi-stage skill timeline and environmental lighting.

Secret:

Exclusive cinematic, distortion, advanced particles and character-specific presentation.

ZERO:

Highest visual complexity, exclusive cinematic, battlefield overlays and unique animation sequences.

ห้ามใช้ Cinematic เดียวกันทุกตัวแล้วเปลี่ยนสี

SKILL TIMELINE SYSTEM

แต่ละสกิลรองรับ:

1. Anticipation
2. Charge
3. Movement
4. Cast
5. Projectile or Attack
6. Impact
7. Damage Event
8. Hit Stop
9. Secondary Effect
10. Recovery
11. Return to Idle

Animation Timeline ต้องสัมพันธ์กับ Combat Events

ไม่ให้ FPS หรือการ Skip Cinematic ส่งผลต่อผลการต่อสู้

EXTERNAL ASSET INTEGRATION

ทีมผลิตภาพจะจัดส่ง:

- Character Master
- Sprite Sheets
- Portraits
- Splash Art
- VFX Textures
- VFX Sprite Sheets
- Particle Textures
- Cinematic Layers
- Evolution Artwork

สร้าง Asset Manifest สำหรับตัวละครแต่ละตัวโดยระบุชื่อไฟล์ ขนาด จำนวนเฟรม Pivot, Anchor, Blend Mode, Render Layer และระยะเวลา Animation

ใช้ Character ID ที่คงที่

ตรวจสอบข้อมูลเดิมก่อน Migration

ห้ามเปลี่ยน ID โดยไม่จัดทำ Mapping และรักษา Save Data

PERFORMANCE

ใช้ Object Pooling, Texture Atlas, Particle Budget, Effect Culling และ Asset Lazy Loading

รองรับ:

- Low Effects
- Medium Effects
- High Effects
- Ultra Effects
- Reduced Motion
- Skip Ultimate Cinematic
- Skip Summon Cinematic

การลดคุณภาพเอฟเฟกต์ต้องไม่เปลี่ยนผล Gameplay

CHARACTER PREVIEW TOOL

สร้าง Developer Preview สำหรับตรวจสอบตัวละครแต่ละตัว

รองรับ:

- Preview Idle
- Preview Basic Attack
- Preview Skill
- Preview Ultimate
- Preview Passive Trigger
- Preview Evolution
- Preview Shiny
- Preview Summon
- Preview VFX Layers
- Adjust Playback Speed
- Pause
- Frame Step
- Restart
- Show Hitbox
- Show Pivot
- Show Anchor
- Show Particle Count
- Show FPS

Preview ต้องไม่เปลี่ยนข้อมูลผู้เล่นหรือใช้ทรัพยากรจริง

ACCEPTANCE CRITERIA

ตัวละครแต่ละตัวต้องมี Combat Identity ชัดเจน

ผู้เล่นควรแยกแยะตัวละครได้จากรูปแบบการต่อสู้และเอฟเฟกต์ แม้ไม่เห็นชื่อ

ตัวละครระดับสูงต้องมี Presentation ที่พิเศษขึ้น แต่ตัวละครระดับต่ำยังต้องสวยและมีประโยชน์

ห้ามอ้างว่าตัวละครสมบูรณ์หากยังขาด Asset หรือยังไม่ได้ทดสอบ

ให้เริ่มจากตัวละครตัวแทนทั้ง 6 ระดับก่อน แล้วจึงขยายระบบไปยังตัวละครทั้ง 50 ตัว

ไม่ต้องยึดติดกับระบบเก่า หาก Architecture ใหม่สามารถรองรับความหลากหลายของตัวละครได้ดีกว่า

สร้าง Original IP ที่มีเอกลักษณ์ของตัวเอง และรักษาคุณภาพทั้ง Gameplay, UI/UX, Animation, VFX และ Cinematic.
