# KAITO PROJECT — ORIGINAL GAME DEVELOPMENT MASTER SPECIFICATION V4

> Source directive from the project owner, kept verbatim. Do not edit; add clarifications in `docs/MASTER_SPEC.md`.

1. PROJECT VISION

พัฒนาเกม Original Premium Anime Pixel Idle RPG ที่มีเอกลักษณ์ของตัวเอง โดยผสมผสานองค์ประกอบดังนี้

- 2D Pixel Art Auto Battle
- Premium Anime Fantasy UI/UX
- Cinematic Combat VFX
- Character Collection RPG
- Character Evolution & Progression
- Cinematic Summoning
- Idle & Offline Progression
- High Quality Reward Presentation

เกมต้องมีความรู้สึกเหมือนเกมเชิงพาณิชย์ที่พร้อมเปิดให้บริการจริง ไม่ใช่เกม Prototype หรือเว็บไซต์ที่มีตัวละครเคลื่อนไหวอยู่บนหน้าจอ

ใช้ตัวละคร ชื่อ กราฟิก และทรัพย์สินของ Kaito Project เองทั้งหมด

2. DEVELOPMENT RULES

- พัฒนาต่อจาก Source Code ปัจจุบัน
- ตรวจสอบระบบและ Asset ที่มีอยู่ก่อนเริ่ม
- รักษาระบบที่ทำงานได้แล้ว
- ไม่สร้างโปรเจกต์ใหม่ทับของเดิม
- สร้าง Git Checkpoint ก่อนแก้ไข
- ใช้ Component และ Engine กลางที่นำกลับมาใช้ซ้ำได้
- ลงมือแก้ไขโค้ดจริง ไม่หยุดเพียงแค่การเสนอแผน
- ทุกระบบต้องเชื่อมโยงกับ Game Logic จริง
- ห้ามสร้างปุ่มหรือระบบจำลองแล้วรายงานว่าเสร็จ
- ใช้ภาพอ้างอิงที่แนบมาเพื่อศึกษาหลักการจัดองค์ประกอบและประสบการณ์ผู้เล่น โดยออกแบบทรัพย์สินและหน้าต่างเกมใหม่ให้มีเอกลักษณ์ของเราเอง

3. CORE GAMEPLAY LOOP

Summon → Build Team → Auto Battle → Clear Waves → Collect Rewards → Upgrade → Evolution → Unlock Content → Repeat

ผู้เล่นสามารถเปิดหน้าต่างจัดการตัวละคร อุปกรณ์ สัตว์เลี้ยง และระบบอื่น ๆ ได้ในขณะที่การต่อสู้ยังดำเนินอยู่เบื้องหลัง

ทุกกิจกรรมต้องส่งผลต่อความก้าวหน้าของผู้เล่นอย่างแท้จริง

4. MAIN BATTLE SCREEN

ออกแบบหน้าจอเกมเต็มพื้นที่แบบ Landscape

- ฉาก Pixel Art เต็มหน้าจอ
- ทีมผู้เล่นด้านซ้าย
- ทีมศัตรูด้านขวา
- Formation 2×2
- ทีมหลัก 4 ตัวละคร
- Wave Indicator ด้านบน
- Stage Name
- Boss HP Bar
- Player Level
- EXP Progress
- Currency Display
- Combat Speed 1x / 2x / 3x
- Auto Battle
- Auto Ultimate
- DPS Display
- Battle Statistics
- Character Cards ด้านล่าง
- HP และ Energy ของแต่ละตัวละคร
- Skill Cooldown
- เมนูหลักด้านข้าง
- Loot Notification
- Quest Notification
- Event Notification

HUD ต้องไม่บังพื้นที่ต่อสู้มากเกินไป

5. VISUAL ART DIRECTION

ใช้แนวทาง Premium Anime Fantasy ผสม Pixel Art

ฉากและตัวละครใช้ Pixel Art ส่วน UI ใช้กราฟิกความละเอียดสูง มีรายละเอียดและมิติ

ชุดสีหลักที่เสนอ:

- Deep Purple #211632
- Dark Navy #111827
- Midnight Black #0B0B14
- Antique Gold #D4AF37
- Bright Gold #FFE29A
- Crimson #E63960
- Arcane Blue #43BFFF

ใช้กรอบหน้าต่างแบบ Ornamental Fantasy มีขอบซ้อน เงา ไฮไลต์ พื้นผิว และรายละเอียดตามมุม

ไม่ใช้หน้าต่างแบบ Admin Dashboard หรือ Bootstrap ทั่วไป

ไม่ใช้กล่องสี่เหลี่ยมเรียบ ๆ ซ้ำกันทุกหน้า

6. BACKGROUND & ENVIRONMENT

สร้างฉากแบบหลายเลเยอร์

- Far Background
- Background
- Midground
- Battle Ground
- Foreground
- Ambient Particles
- Lighting Layer
- Weather Layer

ฉากที่เสนอ:

1. Japanese Dojo
2. Sakura Forest
3. Moonlit Shrine
4. Bamboo Forest
5. Snow Mountain
6. Demon Castle
7. Ancient Ruins
8. Burning Village
9. Crystal Cavern
10. Celestial Palace
11. Dark Dimension
12. Final Boss Arena

แต่ละฉากต้องมีบรรยากาศเฉพาะตัว

เพิ่ม Parallax, กลีบดอกไม้, ฝุ่น, หมอก, ใบไม้, ฝน, หิมะ, แสงจากหน้าต่าง, คบเพลิง และเงาเคลื่อนไหวตามความเหมาะสม

ฉากต้องมีระยะใกล้และไกล ไม่ดูเป็นภาพแบนที่นำมาวางด้านหลังตัวละครเท่านั้น

7. CHARACTER MOTION — ลดภาระการผลิต Sprite

ไม่ต้องสร้าง Animation หลายสิบเฟรมสำหรับทุกท่า

ใช้ Sprite ที่มีอยู่ร่วมกับ Code-Based Motion

Animation ขั้นต่ำ:

- Idle
- Dash Forward
- Attack Pose
- Skill Pose
- Hit Reaction
- Dash Back
- Death
- Victory

ใช้ท่าโจมตีประมาณ 2–4 เฟรมตามความเหมาะสม

เพิ่มความรู้สึกเคลื่อนไหวด้วย:

- Position Tween
- Scale
- Rotation
- Squash & Stretch เล็กน้อย
- Afterimage
- Motion Trail
- Impact Flash
- Hit Stop
- Camera Shake

รักษารูปลักษณ์ Kaito และตัวละครที่อนุมัติไว้แล้ว

ห้ามบิดตัวละครจนเสียสัดส่วน ห้ามเปลี่ยนรูปทรงอาวุธหรือท่าจับอาวุธผิดธรรมชาติ

8. COMBAT SYSTEM

ใช้ VFX-Driven Auto Battle

ลำดับโจมตี:

1. เลือกเป้าหมาย
2. เตรียมโจมตี
3. พุ่งเข้าหาเป้าหมาย
4. เปลี่ยนท่าโจมตี
5. แสดง VFX
6. Apply Damage
7. Hit Reaction
8. กลับตำแหน่ง
9. รอรอบโจมตีถัดไป

ค่าจังหวะเริ่มต้น:

- Wind-up: 80–120ms
- Dash: 100–180ms
- Impact: 40–80ms
- Hit Stop: 30–60ms
- Return: 120–200ms

ปรับตาม Attack Speed และประเภทตัวละคร

Damage ต้องเกิดตรง Impact Event

ตัวละครระยะไกลสามารถยิง Projectile หรือร่ายเวทจากตำแหน่งเดิมได้

ระบบต่อสู้ต้องรองรับ Single Target, AoE, Multi Hit, Chain Attack, Heal, Shield, Buff และ Debuff

9. COMBAT VFX ENGINE

สร้างระบบเอฟเฟกต์กลางแบบ Data-Driven

รองรับ:

- Sword Slash
- Cross Slash
- Multi Slash
- Circular Slash
- Energy Beam
- Projectile
- Fireball
- Fire Explosion
- Lightning Strike
- Thunder Chain
- Ice Shard
- Ice Explosion
- Wind Tornado
- Water Wave
- Shadow Burst
- Holy Light
- Magic Circle
- Ground Crack
- Shockwave
- Impact Spark
- Dash Trail
- Afterimage
- Aura
- Shield
- Healing
- Poison
- Bleeding
- Burn
- Freeze
- Stun
- Critical Impact
- Screen Shake
- Hit Stop
- Damage Numbers

VFX ต้องมีหลายเลเยอร์ ได้แก่ Core Effect, Glow, Particles, Trail, Impact และ Dissolve

กำหนดสี ขนาด ระยะเวลา ทิศทาง ความเข้ม และจำนวน Particle ผ่าน Config ได้

ตัวละครแต่ละตัวต้องมี Signature VFX ของตัวเอง

Kaito เน้นดาบ พลังลม แรงอัดอากาศ การพุ่งความเร็วสูง และการฟันต่อเนื่อง

10. ULTIMATE CINEMATIC

เมื่อใช้ Ultimate ให้มีลำดับดังนี้:

- Background Dim
- Character Portrait Cut-in
- Skill Name Animation
- Energy Charge
- Camera Zoom
- Character Dash หรือ Cast
- Main VFX
- Impact Flash
- Screen Shake
- Damage Resolution
- Return to Battle

ระยะเวลาประมาณ 1–3 วินาที

รองรับ Skip Cinematic และ Reduced Effects

หากหลายตัวละครใช้ Ultimate พร้อมกัน ต้องมีระบบจัดการ Visual Queue

ไม่ให้เอฟเฟกต์บังหน้าจอจนผู้เล่นมองไม่เห็นการต่อสู้

11. DAMAGE NUMBER & BATTLE FEEDBACK

แยกการแสดงผลตามประเภท:

- Normal Damage: สีขาว
- Critical Damage: สีทองหรือส้ม
- Healing: สีเขียว
- Shield: สีฟ้า
- Damage Over Time: สีตามธาตุ
- Miss
- Dodge
- Block
- Immune
- Weakness
- Overkill

เพิ่มการลอยขึ้น การขยายตัวช่วง Impact และการจางหาย

Critical Hit ต้องมีน้ำหนักและ Feedback มากกว่า Normal Hit

จัดการจำนวน Damage Number บนหน้าจอเพื่อไม่ให้รก

12. CHARACTER SYSTEM

ข้อมูลตัวละคร:

- Character ID
- Name
- Rarity
- Element
- Class
- Role
- Level
- EXP
- HP
- ATK
- DEF
- Attack Speed
- Critical Rate
- Critical Damage
- Dodge
- Lifesteal
- Energy
- Resistance
- Passive Skill
- Active Skill
- Ultimate
- Trait
- Potential
- Equipment
- Evolution
- Awakening
- Skin
- Shiny Variant
- Collection Status

Role ประกอบด้วย Tank, DPS, Burst DPS, Support, Healer, Assassin, Controller และ Mage

ให้แต่ละตัวละครมีความสามารถเฉพาะตัวและมีประโยชน์ในการจัดทีมที่แตกต่างกัน

13. CHARACTER INVENTORY UI

สร้างหน้าต่างจัดการตัวละครคุณภาพสูง

- Character Grid
- Character Portrait
- Rarity Frame
- Animated Border
- Element Icon
- Level Badge
- Trait Icon
- Equipped Badge
- Locked Badge
- Favorite
- New Badge
- Shiny Badge
- Search
- Sort
- Filter
- Multi Select
- Storage Capacity
- Team Preset

เมื่อเลือกตัวละคร ให้แสดง Character Preview ขนาดใหญ่ พร้อม Aura และพื้นหลังตามธาตุ

มีการเคลื่อนไหว Idle เล็กน้อยและสามารถ Preview Skill ได้

Tabs:

- Overview
- Stats
- Skills
- Equipment
- Traits
- Potential
- Evolution
- Skins
- Lore

ปุ่ม Equip, Upgrade, Evolve, Lock, Favorite และ Compare ต้องทำงานจริง

14. TEAM FORMATION

- Formation 2×2
- Frontline / Backline
- Drag & Drop
- Quick Equip
- Remove Character
- Team Preset
- Total Team Power
- Element Synergy
- Role Synergy
- Team Buff Preview

เมื่อเปลี่ยนตัวละคร ให้มี Animation สลับตำแหน่ง

แสดงผลกระทบต่อ Team Power และ Synergy ก่อนยืนยัน

15. SUMMON SCREEN

หน้าสุ่มตัวละครต้องเป็นหนึ่งในหน้าที่สวยที่สุดของเกม

องค์ประกอบ:

- Featured Character Artwork
- Animated Background
- Floating Particles
- Character Aura
- Featured Character Preview
- Banner Title
- Banner Countdown
- Featured Rate
- Currency Display
- Pity Progress
- Summon 1x
- Summon 10x
- Summon 50x หากเหมาะสม
- Summon History
- Drop Rate Details
- Banner Selection
- Skip Animation
- Auto Lock High Rarity

ประเภท Banner:

- Standard
- Featured
- Limited
- Event
- Beginner
- Ticket

ใช้ Config กำหนดราคา อัตราสุ่ม และ Pity

แสดงโอกาสได้รับตัวละครอย่างโปร่งใส

16. RARITY VISUAL SYSTEM

ระดับความหายากที่เสนอ:

Common:

- Gray
- Simple Border

Rare:

- Blue
- Blue Glow

Epic:

- Purple
- Arcane Particles

Legendary:

- Gold
- Golden Aura

Mythic:

- Crimson / Rainbow
- Animated Border

Secret:

- Dark Cosmic
- Dimensional Energy
- Distortion

Divine:

- Celestial Gold
- Animated Rings
- Celestial Particles

Shiny:

- Special Sparkles
- Unique Badge
- Alternate Character Appearance

แต่ละระดับต้องมีกรอบ สี เอฟเฟกต์ เสียง และ Reveal Animation ที่แตกต่างกัน

ไม่ใช่เปลี่ยนเพียงสีของกรอบ

17. SUMMON REVEAL CINEMATIC

สร้างระบบ Reveal แยกจากระบบคำนวณผลสุ่ม

ลำดับ:

1. ตรวจสอบ Currency
2. คำนวณผลสุ่ม
3. บันทึกผลลง Inventory
4. เริ่ม Cinematic
5. แสดงพลังงานสะสม
6. แสดง Silhouette
7. แสดง Rarity Effect
8. เปิดตัวละคร
9. แสดงชื่อและระดับ
10. แสดงผลสรุป

Common:

- Quick Flash
- Quick Reveal

Rare:

- Blue Energy
- Small Sparkles
- Light Burst

Epic:

- Purple Magic Circle
- Floating Particles
- Energy Burst

Legendary:

- Golden Beam
- Golden Particle Explosion
- Camera Zoom
- Animated Rarity Text

Mythic:

- Background Darkening
- Crimson Energy
- Silhouette
- Camera Shake
- Energy Vortex
- Character Entrance
- Cinematic Reveal

Secret:

- Cosmic Background
- Dimensional Crack
- Screen Distortion
- Suspense Sound
- Energy Collapse
- Character-Specific Aura
- Unique Entrance
- Secret Reveal Text

Divine:

- Celestial Background
- Multiple Energy Rings
- Starfield
- Golden Light
- Unique Character Cinematic
- Divine Reveal

Shiny:

- Special Sparkle Pattern
- Unique Sound
- Shiny Badge
- Alternate Character Appearance

Secret และ Divine สามารถมี Cutscene เฉพาะตัวละครได้

ให้สร้าง Cinematic Timeline Engine กลาง เพื่อเพิ่มตัวละครใหม่โดยไม่ต้องเขียนระบบใหม่ทั้งหมด

ผลสุ่มต้องไม่เปลี่ยนตาม Animation และห้ามแสดงผลหายากปลอม

18. MULTI SUMMON RESULT

- Character Card Reveal
- Sequential Reveal
- Reveal All
- Skip All
- Highest Rarity Highlight
- New Character Badge
- Duplicate Counter
- Shiny Indicator
- Lock Character
- View Character
- Summon Summary
- Currency Remaining

ตัวละครหายากต้องมีการนำเสนอพิเศษก่อนกลับสู่หน้าผลรวม

ผู้เล่นสามารถเปิดดู Cinematic ซ้ำได้จาก Collection หากมีการรองรับ

19. TRAIT REROLL

ระบบ Trait ที่เสนอ:

- Swift
- Strong
- Precision
- Guardian
- Berserker
- Vampire
- Celestial
- Eclipse
- Transcendent

แต่ละ Trait มี Icon, Rarity, Description และ Stat Modifier

หน้าต่าง Reroll:

- Current Trait
- New Trait
- Stat Comparison
- Reroll Cost
- Available Materials
- Trait Odds
- Reroll History

เมื่อได้รับ Trait หายาก ให้มี Jackpot Animation, Aura, Particle และเสียงพิเศษ

มี Confirmation ก่อนแทนที่ Trait ระดับสูง

20. POTENTIAL SYSTEM

ระดับ Potential:

D, C, B, A, S, SS, SSS

แยกตาม HP, ATK, DEF, Speed และ Critical

แสดงค่าเดิมและค่าใหม่อย่างชัดเจน

เมื่อได้ SSS ให้มีเอฟเฟกต์พิเศษ

ระบบ Lock Stat เป็นตัวเลือกตาม Balance ของเกม

21. EVOLUTION & AWAKENING

หน้าต่างเปรียบเทียบ Before / After

- Base Character
- Evolved Character
- Stat Increase
- New Skill
- New Passive
- Required Level
- Required Materials
- Required Quest
- Evolution Cost

Evolution Cinematic:

1. Energy Charge
2. Magic Circle
3. Character Silhouette
4. Transformation
5. Light Burst
6. New Form Reveal
7. Stat Increase Animation
8. New Skill Unlocked

ใช้ Sprite ร่างที่ได้รับอนุมัติแล้วเท่านั้น

22. GEAR SYSTEM

ประเภท:

- Weapon
- Armor
- Accessory
- Relic

ฟังก์ชัน:

- Equip
- Unequip
- Enhance
- Refine
- Reforge
- Craft
- Salvage
- Lock
- Compare
- Auto Sell
- Set Bonus

แสดง Main Stat, Sub Stats, Rarity, Level, Equipped Character และ Upgrade Preview

เมื่ออัปเกรดสำเร็จ ให้มี Hammer Impact, Spark, Glow และ Stat Count-up

หากมีโอกาสล้มเหลว ต้องแสดงโอกาสและผลเสียก่อนยืนยัน

23. INVENTORY SYSTEM

- Item Grid
- Item Category
- Rarity Filter
- Search
- Sort
- Item Tooltip
- Quantity
- Stackable Items
- Item Lock
- Multi Select
- Quick Sell
- Material Usage
- Item Source

ไอเทมระดับสูงมี Animated Border และ Glow

เมื่อได้รับของใหม่ ให้มี New Indicator

24. PET & EGG SYSTEM

- Pet Collection
- Egg Hatching
- Pet Rarity
- Pet Level
- Pet Passive
- Equip Pet
- Pet Evolution
- Shiny Pet
- Pet Index

Egg Hatching Sequence:

- Egg Shake
- Egg Crack
- Energy Leak
- Light Burst
- Pet Reveal
- Rarity Effect

สัตว์เลี้ยงหายากต้องมี Reveal Animation เฉพาะระดับ

25. GAME MODES

Story Mode:

- World
- Chapter
- Stage
- Difficulty
- Stage Rewards
- First Clear Reward
- Clear Rating

Infinite Mode:

- Continuous Waves
- Increasing Difficulty
- Milestone Rewards
- Highest Wave Record

Boss Rush:

- Boss Rotation
- Unique Mechanics
- Reward Table
- Clear Record

Elemental Challenge:

- Element Requirements
- Elemental Buffs
- Special Rewards

Dungeon:

- EXP Dungeon
- Gold Dungeon
- Gear Dungeon
- Material Dungeon

Raid:

- Special Boss
- Difficulty
- Raid Currency
- Raid Shop

Secret Boss:

- Unlock Conditions
- Special Encounter
- Exclusive Rewards

World Boss, Guild, PvP, Trading และ Auction House ให้พัฒนาเมื่อ Multiplayer Backend พร้อมจริง

26. BOSS EXPERIENCE

- Boss Entrance
- Boss Name Animation
- Boss Portrait
- Large HP Bar
- Unique Skills
- Telegraph Indicator
- Phase Transition
- Enrage
- Special Attack
- Defeat Animation
- Boss Loot

เมื่อ Boss เปลี่ยน Phase ให้มีการเปลี่ยน Aura, Lighting และ Skill Pattern

Boss ต้องไม่เป็นเพียงศัตรูธรรมดาที่เพิ่ม HP

27. REWARD PRESENTATION

ทุกเหตุการณ์สำคัญต้องมี Visual และ Audio Feedback

- Wave Cleared
- Stage Cleared
- Boss Defeated
- Level Up
- New Character
- Rare Item Drop
- Quest Completed
- Achievement Unlocked
- Evolution Complete
- New World Unlocked
- Collection Milestone

Victory Screen:

- Victory Title
- Stage Name
- Clear Time
- Total Damage
- MVP Character
- Enemies Defeated
- EXP
- Gold
- Gems
- Item Drops
- Character EXP Progress
- Next Stage
- Replay
- Auto Continue

Rare Loot ให้มีลำแสงจากพื้น ประกาย แสงตามระดับ และ Item Reveal

รางวัลทั่วไปใช้ Animation สั้นเพื่อไม่ขัดจังหวะการเล่น

28. OFFLINE & AFK PROGRESSION

- บันทึกเวลาที่ออกเกม
- คำนวณรางวัลจากความสามารถทีมจริง
- จำกัดระยะเวลาสะสมตาม Config
- Offline Duration
- Gold Earned
- EXP Earned
- Materials Earned
- Claim Rewards
- Reward Summary

ป้องกันการรับรางวัลซ้ำและการปรับเวลาเครื่องเพื่อเพิ่มรางวัลโดยมิชอบ

29. QUEST & ACHIEVEMENT

- Daily Quest
- Weekly Quest
- Main Quest
- Beginner Mission
- Character Quest
- Evolution Quest
- Collection Reward
- Login Reward
- Event Mission
- Achievement
- Battle Pass หากเหมาะสม

มี Progress Animation และ Claim Feedback

รางวัลต้องรับได้เพียงครั้งเดียวตามเงื่อนไข

30. COLLECTION INDEX

สร้างหน้าสมุดสะสมตัวละครและไอเทม

- Unlocked Character
- Locked Silhouette
- Rarity Category
- Element Category
- Collection Progress
- Completion Rewards
- Character Lore
- Evolution Forms
- Shiny Collection

เมื่อปลดล็อกตัวละครใหม่ ให้มี Collection Unlock Animation

31. UI/UX COMPONENT LIBRARY

สร้าง Component กลาง:

- Ornamental Window Frame
- Modal
- Tab
- Primary Button
- Secondary Button
- Icon Button
- Character Card
- Item Card
- Rarity Frame
- Currency Bar
- Progress Bar
- Tooltip
- Notification
- Confirmation Dialog
- Scrollbar
- Dropdown
- Search
- Filter
- Toggle
- Loading Indicator
- Empty State
- Error State

ทุก Component ต้องใช้ Design Token กลาง

รองรับ Theme ตามธาตุ ระดับความหายาก และกิจกรรม

32. UI MOTION

เพิ่ม Micro Interaction:

- Button Hover Glow
- Button Press Scale
- Card Hover Lift
- Animated Selected Border
- Tab Transition
- Modal Entrance
- Modal Exit
- Currency Count-up
- EXP Fill
- HP Drain
- Energy Charge
- Notification Slide-in
- Tooltip Fade
- Reward Pop
- Unlock Burst
- Shimmer
- Floating Particles

Animation ทั่วไปประมาณ 100–250ms

ต้องตอบสนองรวดเร็วและไม่ทำให้ผู้เล่นเสียเวลารอโดยไม่จำเป็น

33. AUDIO SYSTEM

แยก Audio Mixer:

- Music
- UI
- Combat
- Ambient
- Voice
- Cinematic

เสียงที่ต้องมี:

- Button Click
- Menu Open
- Sword Slash
- Impact
- Critical Hit
- Skill Cast
- Ultimate
- Wave Clear
- Boss Entrance
- Victory
- Defeat
- Level Up
- Summon
- Legendary Reveal
- Mythic Reveal
- Secret Reveal
- Divine Reveal
- Evolution
- Egg Hatch
- Item Upgrade

ใช้เสียงต้นฉบับของโปรเจกต์หรือเสียงที่มีสิทธิ์ใช้งาน

รองรับ Volume Control แยกประเภท

34. ASSET PRODUCTION

ใช้ Asset เดิมให้มากที่สุด

ลดเวลาสร้าง Sprite จำนวนมาก แล้วเน้น VFX, UI และ Cinematic

จัดโครงสร้าง Asset Library:

- backgrounds/
- environments/
- characters/
- portraits/
- animations/
- ui/frames/
- ui/buttons/
- ui/icons/
- ui/rarity/
- items/
- skills/
- vfx/
- particles/
- cinematics/
- audio/

จัดทำ Asset Manifest ระบุชื่อไฟล์ ขนาด จำนวนเฟรม Anchor Point และตำแหน่งใช้งาน

หาก Asset ขาด ให้สร้าง Missing Asset List และ Image Generation Prompt สำหรับผลิตต่อ

ไม่ใช้ Asset ที่ผิด Anatomy หรือไม่ตรงกับ Character Master

35. PERFORMANCE

รองรับ Desktop, Tablet และ Mobile Landscape

- เป้าหมาย 60 FPS
- Low Quality Mode 30 FPS
- Particle Object Pooling
- Texture Atlas
- Lazy Loading
- Asset Caching
- Render Culling
- Damage Number Limit
- VFX Quality Settings
- Reduced Motion
- Reduced Flashing
- Screen Shake Toggle
- Skip Cinematic

หลีกเลี่ยงการสร้าง DOM จำนวนมากสำหรับ Particle

เปิดหน้าต่าง UI แล้วการต่อสู้ต้องไม่หยุดหรือกระตุกผิดปกติ

36. DATA INTEGRITY

แยก Game Logic ออกจาก Presentation

- Damage ไม่ขึ้นกับ FPS
- Summon Result ไม่ขึ้นกับ Animation
- Currency Transaction ต้องไม่ซ้ำ
- Inventory ต้องไม่สูญหายเมื่อ Refresh
- Save Data Versioning
- Save Migration
- Duplicate Reward Prevention
- Negative Currency Prevention
- Equipment Ownership Validation
- Material Validation

หากเป็นเกมออนไลน์ ให้ใช้ Server Authority สำหรับระบบสำคัญ

37. DEVELOPER PREVIEW TOOLS

สร้าง Development Panel สำหรับทดสอบ:

- Spawn Enemy
- Spawn Boss
- Test Character
- Test Skill
- Test VFX
- Test Ultimate
- Preview Common Reveal
- Preview Rare Reveal
- Preview Epic Reveal
- Preview Legendary Reveal
- Preview Mythic Reveal
- Preview Secret Reveal
- Preview Divine Reveal
- Preview Shiny Reveal
- Preview Trait Jackpot
- Preview Evolution
- Preview Egg Hatch
- Preview Rare Loot
- Preview Victory Screen
- FPS Monitor
- Simulate Battle
- Reset Test Save

ต้องปิด Debug Tools ใน Production

38. DEVELOPMENT PRIORITY

P0: Audit Source Code และ Asset เดิม

P1: Main Battle Screen, Background, HUD และ Design System

P2: Combat Motion, VFX Engine และ Ultimate

P3: Summon Screen, Cinematic Reveal และ Rarity System

P4: Character Inventory, Character Detail และ Team Formation

P5: Gear, Trait, Potential, Evolution และ Awakening

P6: Story, Infinite, Boss, Dungeon, Pets และ Rewards

P7: Audio, Performance, Responsive และ Polish

P8: Multiplayer Features เมื่อ Backend พร้อม

ให้ทำระบบหลักที่ผู้เล่นใช้งานบ่อยให้สวยและสมบูรณ์ก่อน

39. ACCEPTANCE CRITERIA

- เกมเริ่มและเล่นได้จริง
- จัดทีมได้
- Auto Battle ทำงาน
- ตัวละครพุ่งโจมตีและกลับตำแหน่ง
- VFX ตรงกับจังหวะ Impact
- Ultimate ทำงาน
- Wave เปลี่ยนได้
- Boss ทำงาน
- เปิด UI ระหว่างต่อสู้ได้
- Summon หัก Currency ถูกต้อง
- Pity ทำงาน
- Cinematic แสดงตาม Rarity จริง
- Skip Animation ไม่ทำให้ผลสุ่มสูญหาย
- Inventory อัปเดตจริง
- Gear เพิ่ม Stat จริง
- Trait เปลี่ยน Stat จริง
- Evolution เปลี่ยนร่างและความสามารถจริง
- Reward รับซ้ำไม่ได้
- Save และ Load ทำงาน
- Responsive ทำงาน
- ไม่มี Console Error ที่กระทบ Gameplay
- ไม่มีปุ่มหลอก
- ไม่มีระบบ Placeholder ที่รายงานว่าเสร็จ

40. REQUIRED DELIVERABLES

1. Source Code ที่แก้ไขจริง
2. Feature Audit
3. Updated Architecture
4. Asset Manifest
5. Missing Asset List
6. Asset Generation Prompts
7. Before/After Screenshots
8. Gameplay Recording
9. Combat VFX Recording
10. Summon Cinematic Recording
11. UI/UX Preview
12. Test Report
13. Performance Report
14. Known Issues
15. Next Development Tasks

ห้ามรายงาน PASS หากไม่ได้ทดสอบจริง

หากมีข้อจำกัดให้ระบุ BLOCKED พร้อมเหตุผล

เริ่มตรวจสอบโปรเจกต์และลงมือพัฒนาทันที โดยเน้นความสวยงามของ UI/UX, Combat VFX, Background, Cinematic Summon และ Reward Presentation เป็นหลัก

เป้าหมายสุดท้ายคือ Original Premium Anime Pixel RPG ที่เล่นได้จริง มีเอกลักษณ์ มีระบบครบถ้วน และสามารถขยายตัวละคร ฉาก สกิล และเนื้อหาใหม่ในอนาคตได้อย่างมีประสิทธิภาพ
