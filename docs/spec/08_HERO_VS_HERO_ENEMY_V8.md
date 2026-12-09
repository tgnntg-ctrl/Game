# KAITO — HERO VS HERO ENEMY SYSTEM OVERRIDE V8.0 (verbatim user directive, 2026-12-09)

ข้อกำหนดนี้มีผลเหนือข้อกำหนดเดิมทั้งหมดที่เกี่ยวข้องกับ Enemy, Monster และ Boss Production

CORE COMBAT DIRECTION

เปลี่ยนระบบต่อสู้เป็น Hero vs Hero Auto Battle RPG

ไม่ต้องสร้าง Monster Roster หรือ Enemy Sprite แยกต่างหาก

ใช้ Approved Character Roster ทั้ง 50 ตัวเป็นแหล่งข้อมูลกลางสำหรับ:

- Player Heroes
- AI Enemy Heroes
- Story Enemies
- Elite Enemies
- Stage Bosses
- Infinite Mode
- Challenge Mode
- Raid Boss Variants
- PvP

SHARED CHARACTER ASSET SYSTEM

Player และ Enemy ต้องใช้ Character Definition และ Asset ชุดเดียวกัน

ใช้ร่วมกันทั้ง:

- Pixel Sprite Master
- Idle Animation
- Basic Attack Animation
- Skill Animation
- Ultimate Animation
- Signature Basic Attack VFX
- Signature Skill VFX
- Signature Ultimate VFX
- Persistent Status VFX
- Anime Portrait
- Evolution Assets
- Shiny Assets

ห้ามสร้าง Asset ซ้ำสำหรับ Enemy

แยก Combat Instance, HP, Energy, Cooldown, Status และ Team Ownership ของแต่ละฝ่ายออกจากกัน

Enemy หันหน้าเข้าหาฝ่ายผู้เล่นโดยใช้ Facing Direction และ Sprite Transform ที่เหมาะสม

ตรวจสอบ Weapon Orientation, VFX Direction, Projectile Direction และ Anchor หลังกลับด้านภาพ

PROCEDURAL ENEMY GENERATION

สร้างระบบสุ่มทีมศัตรูแบบ Data Driven

Enemy Team Generator ต้องพิจารณา:

- World
- Chapter
- Stage
- Wave
- Difficulty
- Rarity Weight
- Combat Power Budget
- Hero Role
- Element
- Team Composition
- Skill Synergy
- Boss Modifier
- Random Seed

ระบบต้องสุ่มได้หลากหลาย ไม่ใช้ศัตรูชุดเดิมซ้ำตลอดเวลา

รองรับศัตรูทุกระดับ Rarity ตามเงื่อนไขของแต่ละด่าน

ตัวละครระดับสูงสามารถปรากฏในด่านระดับต่ำได้เมื่อเหมาะสม แต่ต้องใช้ Enemy Stat Scaling เพื่อไม่ให้ยากเกินไป

ENEMY DIFFICULTY SYSTEM

รองรับ Difficulty Tier:

- Normal
- Advanced
- Elite
- Mini Boss
- Boss
- Legendary Boss
- Secret Boss
- Endgame Boss

Difficulty Tier ต้องแยกออกจาก Character Rarity

ตัวละคร Rare สามารถเป็น Boss ได้

ตัวละคร Secret สามารถเป็น Normal Enemy ได้

ปรับความยากผ่าน Enemy Level, HP, ATK, DEF, Speed, Critical, Skill Multiplier, Energy Gain, Cooldown และ AI Behavior

ห้ามเปลี่ยน Base Stats ของฮีโร่ที่ผู้เล่นครอบครองเพื่อปรับสมดุลศัตรู

COMBAT POWER BUDGET

กำหนดงบพลังรวมของศัตรูแต่ละ Wave

ตรวจสอบพลังรวมก่อนยืนยันทีมศัตรู

ป้องกันการสุ่มทีมที่มี Burst Damage, Crowd Control, Healing หรือ Shield สูงเกินขอบเขตของด่าน

ควบคุมจำนวน Ultimate ที่ศัตรูสามารถใช้พร้อมกันในด่านต้น

ห้ามสร้าง Difficulty Spike ที่ไม่สมเหตุสมผล

Difficulty ต้องอิง Stage Progression เป็นหลัก ไม่เพิ่มตามพลังทีมผู้เล่นตลอดเวลา เพราะผู้เล่นต้องรู้สึกได้ว่าการอัปเกรดฮีโร่ทำให้ผ่านด่านเดิมง่ายขึ้น

BOSS SYSTEM

ใช้ Hero จาก Roster มาสร้าง Boss Variant โดยไม่ต้องสร้าง Sprite ใหม่

เพิ่มความโดดเด่นด้วย:

- Boss Entrance
- Boss HP Bar
- Aura
- Scale Modifier
- Ground Effects
- Screen Shake
- Special Lighting
- Boss Phase Transition
- Enhanced Skill VFX
- Special Attack Pattern
- Victory Reward Presentation

Boss ต้องมีความแตกต่างด้านกลไก ไม่ใช่เพียงเพิ่ม HP จำนวนมาก

COMBAT PRESENTATION

Enemy ต้องใช้ Animation และ Signature VFX ของตัวละครนั้นจริง

รองรับการโจมตีทั้งสองทิศทาง

ใช้ Engine Tween สำหรับ Dash และ Return

ไม่ต้องใช้ Run, Hit, Guard, Death หรือ Victory Sprite Sheet

ใช้ Engine Feedback สำหรับ Hit Flash, Knockback, Fade Out และการเปลี่ยน Wave

VFX ต้องไม่ติดพื้นหลังหรือดูเหมือนภาพแปะบนสนาม

DEVELOPMENT REQUIREMENTS

สร้าง Enemy Team Generator และ Enemy Difficulty Controller ที่ใช้ซ้ำได้ทุก Game Mode

สร้าง Developer Preview สำหรับ:

- เลือก Stage
- เลือก Difficulty
- สุ่ม Enemy Team
- กำหนด Random Seed
- ตรวจสอบ Combat Power
- Preview Enemy Skill
- จำลอง Boss Fight
- ทดสอบทีมจำนวนมากแบบอัตโนมัติ

บันทึกผล Win Rate, Battle Duration, Damage Distribution และ Difficulty Spike

ห้ามรายงาน PASS โดยไม่มีผลทดสอบจริง

ตรวจสอบระบบ Enemy เดิมและปรับปรุงหรือสร้างใหม่ได้ตาม Development Freedom Directive

ดำเนินการจริงทันที ไม่ใช่เพียงจัดทำแผนงาน

ไม่ต้องรอ Monster Assets อีกต่อไป
