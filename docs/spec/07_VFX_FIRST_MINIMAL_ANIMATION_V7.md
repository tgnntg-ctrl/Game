KAITO — VFX-FIRST COMBAT ENGINE & MINIMAL ANIMATION OVERRIDE V7.0

คำสั่งฉบับนี้มีผลแทนข้อกำหนดด้าน Character Animation และ Combat Movement ที่ขัดแย้งกับ Master Prompt ก่อนหน้าทั้งหมด

1. CORE COMBAT PHILOSOPHY

พัฒนาเกมเป็น Premium Anime Pixel Idle RPG ที่เน้นความสวยงามของ Combat VFX, Game Feel, Camera Motion และ Cinematic

ไม่ต้องใช้ระบบ Animation ตัวละครที่ซับซ้อนเกินความจำเป็น

ตัวละครสามารถพุ่งเข้าโจมตีศัตรูและพุ่งกลับตำแหน่งเดิมได้โดยไม่มี Running Animation

2. REQUIRED CHARACTER ANIMATIONS

รองรับ Sprite Sheet หลักเพียง 4 ประเภท

- Idle — 4 frames
- Basic Attack — 3 frames
- Skill — 4 frames
- Ultimate — 4 frames

รวม Pixel Sprite Master สำหรับใช้อ้างอิง

ห้ามกำหนด Animation อื่นเป็น Required Dependency

3. CANCELLED SPRITE REQUIREMENTS

ไม่ต้องรอ Asset ต่อไปนี้จาก Gemini

- Walk
- Run
- Dash
- Jump
- Hit
- Guard
- Death
- Victory
- Dodge
- Knockback
- Return

หากระบบเดิมบังคับให้มีไฟล์เหล่านี้ ให้ Refactor ระบบและสร้าง Fallback ที่เหมาะสม

4. ENGINE-BASED DASH SYSTEM

สร้างระบบพุ่งโจมตีด้วย Game Engine

Combat Sequence:

1. Idle
2. Anticipation
3. Target Selection
4. Dash Forward
5. Attack Pose
6. Weapon Trail
7. Impact Event
8. Hit Stop
9. Enemy Reaction
10. Dash Return
11. Recovery
12. Idle

ใช้ Position Tween และ Easing ที่เหมาะสม

ระหว่าง Dash ให้ใช้ Attack Preparation Pose หรือ Idle Frame ที่เหมาะสมร่วมกับ Afterimage และ Speed Trail

ห้ามทำให้ตัวละครดูเหมือนเดินเลื่อนช้า ๆ บนหน้าจอ

5. DEFAULT COMBAT TIMING

ใช้ค่าเริ่มต้นสำหรับทดสอบดังนี้

Anticipation: 80–120ms
Dash Forward: 100–180ms
Attack Motion: 80–150ms
Hit Stop: 30–60ms
Impact VFX: 150–400ms
Dash Return: 120–200ms
Recovery: 60–120ms

ค่าทั้งหมดต้องปรับได้ผ่าน Character และ Skill Configuration

ปรับตาม Attack Speed, Weapon Type, Character Role และผลการ Playtest

ห้าม Hardcode ให้ทุกตัวโจมตีเหมือนกัน

6. ATTACK TYPE VARIATION

Melee:
พุ่งเข้าหาศัตรู โจมตี แล้วกลับตำแหน่ง

Ranged:
ยืนตำแหน่งเดิม ยิง Projectile

Mage:
ยืนร่ายพลังหรือเคลื่อนตัวตามรูปแบบสกิล

Tank:
กระแทกพื้น ยกอาวุธ หรือสร้าง Barrier

Support:
สร้าง Heal, Buff, Shield และ Team Aura

Assassin:
Quick Dash, Afterimage, Teleport หรือ Multi-hit

แต่ละประเภทต้องมีจังหวะและเอกลักษณ์แตกต่างกัน

7. HIT WITHOUT HIT SPRITE

ใช้ Sprite ปัจจุบันร่วมกับ

- Brief Damage Flash
- Position Recoil
- Small Knockback
- Impact Particle
- Damage Number
- Hit Stop

ห้ามให้การโดนโจมตีหยุดการต่อสู้เกินความจำเป็น

8. GUARD WITHOUT GUARD SPRITE

ใช้

- Shield Overlay
- Barrier Effect
- Block Spark
- Reduced Knockback
- Block Indicator

ไม่ต้องมี Guard Animation แยก

9. DEATH WITHOUT DEATH SPRITE

ใช้

- Brief Defeat Pause
- Alpha Fade
- Dissolve Mask
- Energy Particle
- Remove Entity

ต้องไม่ทำให้ศัตรูหายไปทันทีโดยไม่มี Visual Feedback

10. VICTORY WITHOUT VICTORY SPRITE

ใช้ Idle Animation ร่วมกับ

- Victory UI
- Reward Reveal
- Camera Motion
- Celebration Particles
- Victory Sound

ไม่ต้องมี Victory Sprite Sheet

11. VFX COMPOSITION ENGINE

สร้างระบบประกอบ VFX แบบ Data-driven

รองรับ

- Rear VFX
- Character Sprite
- Attached Aura
- Weapon Trail
- Front VFX
- Projectile
- Ground Effect
- Impact
- Particle
- Screen Effect
- Cinematic Overlay

แต่ละ Layer ต้องควบคุมตำแหน่ง เวลา Scale Rotation Alpha และ Blend Mode ได้อย่างอิสระ

ห้ามนำภาพเอฟเฟกต์มาแปะเป็นสี่เหลี่ยมบนสนาม

12. ASSET PROCESSING

รักษาข้อกำหนด Asset Processing Pipeline ที่ได้รับก่อนหน้านี้ทั้งหมด

- Background Removal
- Alpha Cleanup
- Edge Decontamination
- Frame Isolation
- Pivot Alignment
- Anchor System
- Texture Atlas
- Texture Bleeding Prevention
- Pixel Perfect Rendering

ห้ามมีเศษภาพจากเฟรมข้างเคียงหรือเอฟเฟกต์อื่นติดมาปะปน

ใช้ Dynamic Contact Shadow และ Environmental Lighting เพื่อให้ตัวละครกลมกลืนกับฉาก

13. COMBAT EVENT SYNCHRONIZATION

แยก Gameplay Logic ออกจาก Visual Animation

Damage Event, Shield Event, Heal Event และ Status Effect ต้องเกิดตามข้อมูลการต่อสู้จริง

VFX และ Animation ต้องสัมพันธ์กับ Event Timeline

ห้ามคำนวณ Damage ซ้ำเพราะ Animation เล่นซ้ำ

ห้ามให้การ Skip Cinematic เปลี่ยนผลการต่อสู้

14. RARITY VISUAL SYSTEM

สร้างระบบ Visual Tier ทั้ง 6 ระดับ

RARE:
Clean Motion + Basic Signature Impact

EPIC:
Layered VFX + Afterimage

LEGEND:
Unique Weapon Trail + Ultimate Cut-in

MYSTIC:
Multi-stage VFX + Dynamic Lighting

SECRET:
Exclusive Cinematic + Distortion + Dimensional Effects

ZERO:
Exclusive Battlefield Transformation + Advanced Cinematic Composition

ระดับสูงต้องมีเอกลักษณ์ ไม่ใช่เพียงเพิ่ม Particle หรือ Scale

15. PERFORMANCE OPTIMIZATION

ใช้ Object Pooling, Sprite Batching, Texture Atlas, Particle Budget และ Adaptive Quality

ตั้งเป้า 60 FPS บนอุปกรณ์ที่รองรับ

รองรับโหมดลดเอฟเฟกต์และ Reduced Motion

จำกัด Screen Shake และ Flash เพื่อไม่ให้รบกวนการเล่น

รองรับการต่อสู้อัตโนมัติเป็นเวลานานโดยไม่เกิด Memory Leak

16. SUMMON CINEMATIC

นำเวลาที่ประหยัดจากการลด Character Animation ไปเพิ่มคุณภาพระบบสุ่มตัวละคร

สร้าง Cinematic ที่แตกต่างกันตาม Rarity ทั้ง 6 ระดับ

ใช้ Layered Reveal, Portal, Silhouette, Lighting, Particle, Camera Motion และ Sound Synchronization

ผลสุ่มต้องถูกบันทึกก่อนเริ่ม Cinematic

รองรับ Skip และ Replay โดยไม่สุ่มหรือมอบรางวัลซ้ำ

17. ACCEPTANCE CRITERIA

- ตัวละครพุ่งโจมตีได้โดยไม่มี Running Sprite
- ตัวละครกลับตำแหน่งเดิมได้อย่างถูกต้อง
- ไม่มี Sprite หายหรือ Error จาก Animation ที่ยกเลิก
- ตัวละครไม่สั่นจากการตัดเฟรม
- ไม่มีพื้นหลังหรือขอบสีติด Sprite
- ไม่มี VFX จากเฟรมอื่นปะปน
- เอฟเฟกต์สัมพันธ์กับอาวุธและตำแหน่งโจมตี
- Melee, Ranged, Mage, Tank และ Support มีรูปแบบแตกต่างกัน
- ตัวละครและฉากดูเป็นส่วนหนึ่งของโลกเดียวกัน
- การต่อสู้ลื่นไหลและมีน้ำหนัก
- Ultimate และ Summon สวยงามตาม Rarity
- ระบบต่อสู้ยังทำงานถูกต้องเมื่อปิดเอฟเฟกต์

FINAL EXECUTION DIRECTIVE

ตรวจสอบ Combat Engine และ Asset Dependency เดิม

สร้าง Git Checkpoint ก่อนแก้ไขขนาดใหญ่

Refactor หรือ Rebuild ส่วนที่ไม่เหมาะสมได้ตามความจำเป็น

รักษา Asset และข้อมูลที่ได้รับอนุมัติแล้ว

เริ่มทดสอบ Vertical Slice ด้วย Character ID 001 หรือ Kaito ที่มี Asset พร้อม

ทดสอบ Dash, Attack, Skill, Ultimate, Hit, Guard, Death และ Victory ผ่าน Game Engine จริง โดยไม่ใช้ Sprite Sheet ที่ยกเลิก

รายงานผลทดสอบจริงพร้อม Screenshot, Gameplay Preview, Performance Report และ Known Issues

ห้ามหยุดเพียงการวางแผน ให้ดำเนินการพัฒนาจริง
