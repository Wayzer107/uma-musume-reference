# Skills and Race Mechanics

<!-- source: pages 218; headings: Skills  -->
<a id="skills-218-1"></a>

# Skills 
https://gametora.com/umamusume/skills  
Many skills will have a strategy or distance requirement, seen in angle brackets in the skill 
description, such as ＜作戦・先行＞. Naturally, you shouldn’t take any skills that don’t match 
your strategy or distance, as they won’t do anything. 
<!-- source: pages 218; headings: Conditions  -->
<a id="conditions-218-1"></a>

## Conditions 
Every skill has certain conditions it must meet in order to be able to activate. After meeting 
these conditions, if it’s not a green skill, it will do a check against your wisdom to see if the skill 
activates. An @ indicates an “or” condition, while an & indicates an “and” condition. In the order 
of operations, & comes before @. You know, P&MD@S. 
 
running_style - This means the skill will only trigger with a certain running style. The skill 
description will tell you which style. 
distance_type - This means the skill will only trigger on a certain distance. 
order - Order refers to your current placement. An order>=2 condition means you have to be 
2nd or worse. 
order_rate - This indicates a percentage of the racers you have to be ahead or behind of. An 
order_rate<=50 means you have to be in the top 50% of racers. 
distance_rate - This skill will activate in a portion of the track dictated by the number. 
distance_rate>=50 means the latter half of the track. 
change_order_onetime - This condition is for when your order changes. If this condition is 
positive (eg change_order_onetime>0) it requires you to be passed, and negative requires you 
to pass someone else. 
straight_random - This picks a random point on a straight to check the other conditions. 
corner_random - This picks a random point on a corner to check the other conditions. 
phase_random - Skills with this condition check a random spot in the indicated phase (0 for 
Opening Leg, 1 for Middle Leg, 2 for Final Leg) to check the rest of the conditions. 
accumulatetime - This shows how many seconds have to have passed before the skill is 
allowed to be activated. 
● A phase_random==0 skill with an accumulatetime condition might pick a point to check 
that’s so early in the race that enough time hasn’t passed, making it impossible to 
activate. Skills with those two conditions are less desirable for this reason. 
near_count - This condition checks the number of other nearby umas. 
is_finalcorner - As you may be able to guess, this checks if it’s the final corner. Includes the 
final straight. 
corner - This condition checks if you’re on a corner. It will be corner!=0 for corner, or corner!=1 / 
corner==0 for straight. 
slope - This condition checks if you’re on a slope, 1 for uphill 2 for downhill. 
is_overtake - This condition checks if you’re currently trying to pass another uma.

<!-- source: pages 219; headings: Green and Purple Skills  -->
<a id="green-and-purple-skills-219-1"></a>

## Green and Purple Skills 
 
The green skills grant you a small buff to your stats if you meet their conditions. The purple ones 
are the opposite, giving a small penalty. These are typically the lowest-priority skills to purchase. 
At the first level, this is +40, and at the second, +60, or -40 in the case of purples. So, it’s better 
to only level them once if at all. 
 
The icon on the skill reflects what stat it increases. From left to right in the picture above, Speed, 
Stamina, Power, Guts, Wisdom, All, Speed. Green skills can increase your stats above the cap. 
 
The value of a green skill relies on how often it activates. Refer to the Races section of this 
document to check for the distance your uma runs. For example, let’s look at the Core Distance 
skills. 
 
If we check the Races section, 90% of Dirt races are on Non-Core Distances, while 75% of Mid 
races are on Core Distances. These skills have wildly different activation rates on those 
distances. 
 
Another interesting thing about this skill in particular is that it gives +40 stamina. Therefore, you 
could use it to give your uma a boost on the longest tracks of a category. In Mile, the longest is 
1800m, a Non-Core Distance. If you’re good on stamina for 1600m but a bit short for 1800m, 
this skill can help make up for it. Likewise for the other categories. 
 
Other skills of note are the コツ skills. These activate based on a strategy, so they will always 
activate if you purchase the correct one. They also give a vision bonus in addition to the wisdom 
bonus.

<!-- source: pages 220; headings: Blue (Recovery) Skills  -->
<a id="blue-recovery-skills-220-1"></a>

## Blue (Recovery) Skills 
 
Recovery skills, as the name implies, restores your uma’s HP during the race. Golden 
recoveries will restore 5.5% of your HP, while white recoveries restore 1.5%. As such, golden 
recoveries are far more important than white ones. 
 
The best recovery skills are the ones that restore HP at a consistent time, such as Big Eater 
seen above. Corner recoveries are also very good. Straight recoveries aren’t ideal, as they 
could trigger at the start or the end of the race where they have less impact. 
<!-- source: pages 220; headings: Gold Recovery Rankings  -->
<a id="gold-recovery-rankings-220-1"></a>

### Gold Recovery Rankings 
Best 
These skills activate consistently at good times. 
● Arc Maestro, Big Eater, Race Planner, Miracle Step, Calm and Composed, Wisdom Eye, 
Trailblazer, Breath of Fresh Air, Cooldown, Relax 
 
Good 
These skills activate consistently, but require uphills or downhills. They will be more consistent 
in longer races, as those more frequently have hills. If you know the track has a hill, eg in 
Champion’s Meeting, then they will be Best. 
● Wild Girl, After School Specialist 
 
Consistent 
These skills activate consistently, but not always at good times. They can trigger at the very end 
of the race and be wasted. 
● The First Star 
 
These skills don’t activate all the time, but they should activate most of the time. 
● Will of Steel, Where the Wind Blows, Calm and Collected, Indomitable Heart, Sleeping 
Lion 
 
Late 
These skills activate in the final leg, so they help a bit but aren’t ideal since they don’t maximise 
your spurt every time. 
● Fight or Flight (activates at low HP),

<!-- source: pages 220; headings:   -->
<a id="source-heading-220-1"></a>

<!-- source: pages 221; headings: Red (Debuff) Skills  -->
<a id="red-debuff-skills-221-1"></a>

## Red (Debuff) Skills 
 
These skills affect the other umas in the race. They won’t affect friendly umas, so don’t worry 
about sabotaging your own teammates with them. 
 
Similar to the green skills, the best debuffs will be the ones that consistently have an effect on 
your opponents. Chasers are close to nonexistent outside of Mid (with Narita Taishin) and Long 
(with Gold Ship), so a skill that debuffs chasers won’t usually be useful outside of those 
distances. 
 
Different debuffs do different things. From left to right on the image above, it’s Speed down, 
Acceleration down, kakari extension, HP down, Vision down. 
<!-- source: pages 221; headings: Orange Skills  -->
<a id="orange-skills-221-1"></a>

## Orange Skills 
 
The first two icons here are for Speed and Acceleration, respectively. The best are the ones with 
good activation times and long durations. You can find a chart of each speed skill’s efficiency in 
this spreadsheet. 
 
Speed skills won’t do anything if you’re not at top speed, and Acceleration skills won’t do 
anything if you are at top speed. 
 
The third type of skill is a lane change skill, which increases the speed at which the uma 
changes lanes. Lane changes are outward in the last leg, and inward otherwise. 
 
The fourth type improves your starts. The white version isn’t very impactful, but the golden 
version is very good and used very often, especially for Runners. There’s also a purple version 
that makes your starts worse, which Gold Ship can get access to by winning Takarazuka Kinen 
twice. 
 
The fifth type affects Vision, which doesn’t actually do anything (unless you’ve had your vision 
debuffed) due to the hard cap on vision being set at the same distance as the default.

<!-- source: pages 222; headings: Aoharu Skills  -->
<a id="aoharu-skills-222-1"></a>

## Aoharu Skills 
The skills you get from the Aoharu scenario have effectiveness based on your team’s total stats. 
Unless you’re in a mode where you race alone or low in the Stadium rankings, you will usually 
have three umas on your team. The skill you get is picked from your team’s highest ranked 
stats, but you can also inherit them. And, yes, they do work outside of the Aoharu scenario. 
 
Green/Purple skills don’t count towards the stat total, but motivation does. 
 
Total Stat 
<1200 
<1800 
<2600 
<3600 
>=3600 
Average Stat 
<400 
<600 
<867 
<1200 
>=1200 
Multiplier 
0.8 
0.9 
1.0 
1.1 
1.2 
 
<!-- source: pages 222; headings: Unique Skills  -->
<a id="unique-skills-222-1"></a>

## Unique Skills 
Unique Skills are unique to each uma. If the uma is 3 star or better, she can pass them down 
through inheritance. However, unique skills passed down this way are much worse, and their 
price prevents them from being an appealing option. They’re essentially white skills with weird 
conditions and longer durations. 
 
When inherited, a unique’s strength is reduced by 0.2, and its duration reduced by 40%. So, a 
usual speed unique with 0.35 strength and 5s duration becomes the same as a good white, 0.15 
strength over 3 seconds. Umas with strong uniques, 0.45 strength and 5s duration, become like 
double-circle strategy skills, 0.25 strength and 3s duration. 
 
Dual uniques are hurt by this a lot. They give +0.25 speed and +0.3 acceleration, so when 
inherited, they only give 0.05 speed and 0.1 acceleration. Gold Ship’s unique is similar. It has 
0.25 strength and 6s duration, so it goes to 0.05 strength and 3.6s duration. 
 
Recovery uniques drop down to the level of white recoveries, from 5.5% HP restored to 1.5%. 
Strong recoveries, like Super Creek and Fantasy Grass, go from 7.5% HP to 3.5%. 
 
The level of a unique skill increases its strength. For recovery skills, it’s increased by 2% per 
level. So, a level 4 Unique recovery would restore 5.83% HP instead of 5.5%. For other skills, 
it’s increased by 1% on the first level up, then 3% on each subsequent level up.

<!-- source: pages 223; headings: Calculating Effectiveness of Skills  -->
<a id="calculating-effectiveness-of-skills-223-1"></a>

## Calculating Effectiveness of Skills 
<!-- source: pages 223; headings: Speed Skills  -->
<a id="speed-skills-223-1"></a>

### Speed Skills 
Speed is simple to calculate. Distance is speed multiplied by time, so we can multiply the skill’s 
effectiveness by the duration. Note that the duration is multiplied by track length / 1000, so on 
longer tracks, the effectiveness will go up. 
 
スピードスター / Speed Star - 0.35 over 1.8s 
0.35m/s * 1.8s = 0.63m 
In 2400m, * 2.4 = 1.512m 
 
ハヤテ一文字 / Like the Wind - 0.35 over 2.4s 
0.35m/s * 2.4s = 0.84m 
In 2400m, * 2.4 = 2.016m 
 
中距離コーナー◎ / Medium Distance Corner ◎ - 0.25 over 3s 
0.25m/s * 3s = 0.75m 
In 2400m, * 2.4 = 1.8m 
<!-- source: pages 223; headings: Acceleration Skills  -->
<a id="acceleration-skills-223-1"></a>

### Acceleration Skills 
Acceleration is more complicated. You have to calculate how long you’d normally take to 
accelerate to top speed, as well as how much distance you cover in that time, then compare 
that to the numbers when accelerating. For these examples we’ll assume 1200 Speed and 1000 
Power, which is fairly realistic. 
 
With 1000 Power, the acceleration is 0.424m/s/s, ignoring Phase Multipliers.. 
Time to get to top speed is (Top Speed - Starting Speed) / Acceleration. 
Distance is 0.5 * Time * (Top Speed + Starting Speed) 
Velocity is Starting Speed + Acceleration * Time 
 
地固め / Groundwork - 0.2 over 3s 
We’ll use 17m/s as the starting speed and 20.3m/s as the top speed, which is about what a 
Runner has in Mile. 
 
Without Groundwork, the time taken is (20.3 - 17) / 0.424 = 7.78s 
The distance covered is 0.5 * 7.78 * (20.3 + 17) = 145.1m 
 
With Groundwork, the time taken is (20.3 - 17) / 0.624 = 5.29s 
The distance covered while accelerating is 0.5 * 5.29 * (20.3 + 17) = 98.66m 
The time spent at top speed is 7.78 - 5.29 = 2.49, which when multiplied by 20.3 = 50.55m 
98.66 + 50.55 = 149.21. Subtract the other number, 145.1, and we get 4.11m gained.

アングリング×スキーミング / Angling x Scheming, Seiun unique - 0.4 over 4s 
This is similar to the Groundwork calculation, but the base speed will be 20m/s, and the top 
speed will be 24.2m/s, normal numbers for a Runner in Mile. 
 
Base Time = (24.2 - 20) / 0.424 = 9.9s 
Distance = 0.5 * 9.9 * (24.2 + 20) = 218.8m 
 
Angling Time = (24.2 - 20) / 0.842 = 4.99s 
Distance = 0.5 * 4.99 * (24.2 + 20) = 110.28m 
Top Speed Time = 9.9 - 4.99 = 4.91, times 24.2 = 118.82m 
Total = 229.1m, difference = 10.3m 
 
Pre-Buff 先手必勝 / Fortune Favors the Fast - 0.4 over 1.2s 
This skill triggers 5 seconds into the acceleration, so we need three steps. After the buff it 
triggers immediately, but I’ll leave this here to show how to calculate skills that trigger later. 
 
Base Time = (20.3 - 17) / 0.424 = 7.78s 
Distance = 0.5 * 7.78 * (20.3 + 17) = 145.1m 
 
Speed after 5s = 17 + 0.424 * 5 = 19.12m/s 
Distance after 5s = 0.5 * 5 * (19.12 + 17) = 90.3m 
Time With Skill = (20.3 - 19.12) / 0.824 = 1.43s 
Distance With Skill = 0.5 * 1.43 * (20.3 + 19.12) = 28.19m 
Top Speed Time = 7.78 - (5 + 1.43) = 1.35s, times 20.3 = 27.4m 
Total = 145.89m, difference = 0.79m 
 
迫る影 / Imminent Shadow - 0.4 over 0.9s 
This skill doesn’t last long enough, so we have to do three steps again. Taishin gets this skill, 
and she’s used in mid, so we’ll assume 2000m, making the duration 1.8s. As a Chaser, we’ll use 
19.9m/s as the base speed, and 24.4m/s as the top speed. 
 
Base Time = (24.4 - 19.9) / 0.424 = 10.61s 
Distance = 0.5 * 10.61 * (24.4 + 19.9) = 235m 
 
Speed after 1.8s with skill = 19.9 + 0.824 * 1.8 = 21.38m/s 
Distance after 1.8s = 0.5 * 1.8 * (21.38 + 19.9) = 37.15m 
Time after Skill = (24.4 - 21.38) / 0.824 = 7.12s 
Distance after Skill = 0.5 * 7.12 * (24.4 + 21.38) = 162.98m 
Top Speed Time = 10.61 - (7.12 + 1.8) = 1.69s, times 24.4 = 41.24m 
Total = 241.37m, difference = 6.37m

<!-- source: pages 225; headings: Stadium PvP Skill Rankings  -->
<a id="stadium-pvp-skill-rankings-225-1"></a>

# Stadium PvP Skill Rankings 
<!-- source: pages 225; headings: Categories  -->
<a id="categories-225-1"></a>

## Categories 
Best - These skills should always be able to activate, wisdom allowing. 
Good - These skills have a condition that means they won’t always activate, but they should still 
activate most of the time. 
Bad - These skills will rarely activate, or if they do, you’re already in a bad position. 
 
For distance skills, they will be marked with RLBC, for Runner Leader Betweener Chaser, to 
show which can make ideal use of the skill. If they’re in parentheses, it will be considered Good. 
So, (R)LB would mean it’s Good for Runners, Best for Leaders/Betweeners, and Bad for 
Chasers. 
 
In general, if a skill has multiple levels, like 逃げのコツ○ to 逃げのコツ◎, you should only take 
the first level, as the second level won’t give you any extra points. In Stadium, it’s quantity over 
quality. You want as many skills to activate as possible and don’t care what they actually do, so 
these rankings are all based on activation frequency. For actual strength, look at them alongside 
this chart. 
<!-- source: pages 225; headings: Generic Green Skills  -->
<a id="generic-green-skills-225-1"></a>

## Generic Green Skills 
Refer to the Races section for your target distance. 
<!-- source: pages 225; headings: Generic Blue Skills  -->
<a id="generic-blue-skills-225-1"></a>

## Generic Blue Skills 
Best 
Corner Recovery - コーナー回復○ / Arc Maestro - 円弧のマエストロ 
Straight Recovery - 直線回復 / Breath of Fresh Air - 好転一息 
Aoharu Stamina - アオハル点火・体 / アオハル燃焼・体 
Triple 7s - スリーセブン 
 
Good 
Shake it Out - ふり絞り 
● Requires 3 other skills to be used in the Final Leg. 
Crowded Calm - ウマ込み冷静 / Where the Wind Blows - どこ吹く風 
Undercover - 隠れ蓑 / Will of Steel - 鋼の意志 
Keep the Pace - ペースキープ / Indomitable Heart - 不屈の心

<!-- source: pages 226; headings: Generic Orange Skills  -->
<a id="generic-orange-skills-226-1"></a>

## Generic Orange Skills 
These rankings are all based on activation frequency, which is ideal only for Stadium. For actual 
strength, for e.g. Champion’s Meeting, look at them alongside this chart. 
 
Best 
Clever Cornerer - コーナー巧者○ / Archline Professor - 弧線のプロフェッサー 
Last Leg - 末脚 / Heart and Soul - 全身全霊 
Straight Skill - 直線巧者 / Like The Wind - ハヤテ一文字 
Corner Accel - コーナー加速○ / Curve Sommelier - 曲線のソムリエ 
Straight Accel - 直線加速 / Gust of Wind - 一陣の風 
Position Sense - ポジションセンス / Star of the Show - 注目の踊り子 
Improvise - 臨機応変 / Magician of the Lane - レーンの魔術師 
Focus - 集中力 / Concentration - コンセントレーション 
Up the Pace - ペースアップ / Now I’m Pumped! - アガッてきた！ 
Aoharu Speed - アオハル点火・速 / アオハル燃焼・速 
Aoharu Power アオハル点火・速 / アオハル燃焼・力 
Aoharu Guts - アオハル点火・根 / アオハル燃焼・根 
Aoharu Wisdom - アオハル点火・賢 / アオハル燃焼・賢 
Glittering Star - 綺羅星 / The First Star - 一番星 
Questionable Strategy - あやしげな作戦 / Gamester - 博打うち 
● Make sure you have excess stamina if you’re using this 
 
Good 
Slipstream - スリップストリーム 
● Can trigger twice in the same race sometimes 
Hold Your Tail High - 尻尾上がり 
Groundwork - 地固め 
● The above 2 require 3 other skills to be activated in the appropriate leg 
Playtime’s Over! - 遊びはおしまいっ！ 
Mountain Climber - 登山家 
Big Fan - ウマ好み / Uma Mania - ウママニア 
Slight Detour - 垂れウマ回避 / Non-stop Girl - ノンストップガール 
<!-- source: pages 226; headings: Generic Red Skills  -->
<a id="generic-red-skills-226-1"></a>

## Generic Red Skills 
Basically all of these will activate consistently, except for the Frantic and Trick ones which 
require an opponent to suffer from kakari (~15% chance per uma). The ones targeting Chasers 
will work less in Short / Mile / Dirt, since Chasers are rarer in those distances. 
 
Trick (Front) - トリック（前）will obviously be better for runners or leaders. 
Trick (Back) - トリック（後）will obviously be better for betweeners or chasers.

<!-- source: pages 227; headings: Runner Skills  -->
<a id="runner-skills-227-1"></a>

## Runner Skills 
Best 
Runner’s Tricks - 逃げのコツ○ (do not double circle) 
Runner’s Corner - 逃げコーナー○ (do not double circle) 
Runner’s Straight - 逃げ直線○ (do not double circle) 
Fast Paced - 急ぎ足 / Escape Artist - 脱出術 
Frontrunner - 先駆け / Fortune Favors the Fast - 先手必勝 
 
Good 
Press Forward, Ready! - 押し切り準備 / Runaway - 逃亡者 
Lead Pride - 先頭プライド / Top Runner - トップランナー 
Leave it to vigour! - 勢い任せ / Wild Girl - じゃじゃウマ娘  
● This skill will trigger more often in longer races, which are more likely to have hills. 
Next Steps - 二の矢 
Danger Avoidance - 危険回避 / Sixth Sense - シックスセンス 
 
Bad 
Restart - リスタート 
<!-- source: pages 227; headings: Leader Skills  -->
<a id="leader-skills-227-1"></a>

## Leader Skills 
Best 
Leader’s Tricks - 先行のコツ○ (do not double circle) 
Nutritional Supplements - 栄養補給 / Big Eater - 食いしん坊 
Favorite Place - 好位追走 / Race Planner - レースプランナー 
Leader’s Corner - 先行コーナー○ (do not double circle) 
Leader’s Straights - 先行直線○ (do not double circle) 
Passing Preparations - 抜け出し準備 / Speed Star - スピードスター 
Clever Step - 巧みなステップ / Technician - 技巧派 
Derangement - かく乱  / Glamorous Perturbation - 幻惑のかく乱 
Head-to-head - 真っ向勝負 / Fierce Competition - 鍔迫り合い 
Stamina Keep - スタミナキープ / Calm and Composed - 余裕綽々. 
 
Good 
Straight Down - 直滑降 / Straight Down Resolution - 決意の直滑降 
● This is more consistent the longer the distance, as longer distances have more hills. 
 
Bad 
Redo - まき直し / Unbreakable Spirit - くじけぬ精神

<!-- source: pages 228; headings: Betweener Skills  -->
<a id="betweener-skills-228-1"></a>

## Betweener Skills 
Best 
Betweener’s Tricks - 差しのコツ○ (do not double circle) 
A Little Break - 小休憩 / Relax - リラックス 
Betweener’s Corner - 差しコーナー○ (do not double circle) 
Betweener’s Straights - 差し直線○ (do not double circle) 
Hard Worker - がんばり屋 / Laborious - 努力家 
Reading Comprehension - 読解力 / Seeing the Big Picture - 大局観 
Quiet Breathing - 静かな呼吸 / Concealed Readiness - 潜伏態勢 
 
Good 
100K Horsepower - 十万バリキ / 1M Horsepower - 百万バリキ 
● This is more consistent the longer the distance, as longer distances have more hills. 
Outside Pass, Ready! - 外差し準備 / Rising Dragon - 昇り龍 
Position Swiper - 位置取り押し上げ / Quick and Decisive - 迅速果断 
Fearless Heart - 恐れぬ心 / Daredevil - 大胆不敵 
 
Bad 
Between the Lines - 差し切り体勢 / Switch-up Pro - 乗り換え上手 
Sharp Gaze - 鋭い眼光 / Watching All Directions - 八方にらみ 
<!-- source: pages 228; headings: Chaser Skills  -->
<a id="chaser-skills-228-1"></a>

## Chaser Skills 
Best 
Chaser’s Tricks - 追込のコツ○ (do not double circle) 
Chaser’s Straights - 追込直線○ (do not double circle) 
Chaser’s Corner - 追込コーナー○ (do not double circle) 
Straight Shot - 直線一気 / Imminent Shadow - 迫る影 
See Right Through - お見通し / Good Visibility! All Clear! - 視界良好！異常なし！ 
Early Gambit - 早仕掛け / Daring Attack - 強攻策 
 
Good 
On Standby - 後方待機 / Sleeping Lion - 眠れる獅子 
● Requires you to be in the bottom 25% in terms of distance to first place. 
Winding Down - 下校の楽しみ / After School Specialist - 下校後のスペシャリスト 
● This is more consistent the longer the distance, as longer distances have more hills. 
Tactician - 策士 / Heavenly Warrior - 天命士 
Sightlines - まなざし / A Passionate Gaze - 熱いまなざし 
Serene - 冷静 / Calm and Collected - 冷静沈着 
Master Trickster - 仕掛け抜群 / Storm and Stress - 疾風怒濤

<!-- source: pages 228; headings:   -->
<a id="source-heading-228-1"></a>

<!-- source: pages 229; headings: Dirt Skills  -->
<a id="dirt-skills-229-1"></a>

## Dirt Skills 
Best for All 
Front Row Aim - 前列狙い / Aim For The Front Row! - 狙うは最前列！ 
Skillful Step 踏み込み上手 / Outstanding Step 抜群の踏み込み (if you have at least 1000 power) 
Pressing Feeling 圧迫感 / Don't Let Your Guard Down 油断大敵 
 
Bad 
R | Cloud of Dust 土煙 / Dancer of the Sands 砂上の舞姫 
Mud Play 泥遊び○ / Mud Master 泥んこマイスター 
 
Others 
(R)LBC Dust Bath ○  砂浴び○ / Leisurely Dust Bath 優雅な砂浴び 
(R)LBC | Recommendation - レコメンド / Trending Charts! - チャート急上昇！ 
RL | Promising Omen 明るい兆し / Victory Opportunity 勝利の機運 
RL(BC) | At Full Speed まっしぐら / Full Speed Ahead! 全速前進！ 
RL | Full of Zeal 意気込み十分 / Aim for the Center! 目指せセンター！ 
BC | Turnaround 盛り返し / Redoubled Efforts 捲土重来 
BC | Clear Head 冴える思考 / Clear and Serene 明鏡止水 (if you have a recovery) 
BC | Rapid Ascent 急浮上 / Blast Mode! 爆走モード！ 
BC | Sandstorm Practice - 砂塵慣れ 
<!-- source: pages 229; headings: Short Skills  -->
<a id="short-skills-229-1"></a>

## Short Skills 
Best for All 
Short Distance Straights - 短距離直線○ (do not double circle) 
Short Distance Corners - 短距離コーナー○ (do not double circle) 
Sprinting Gear - スプリントギア / Sprint Turbo - スプリントターボ 
Calculated Preparations - 仕掛け準備 / Flawless Preparation! - 準備万全！ 
 
Others 
(R)L | Countermeasures - 善後策 / Plan X - プランX 
R(L) | Final Nail - 後方釘付 / Bewitching - 悩殺術 
BC | Wait and See - 様子見 
BC | Draw Forward - 詰め寄り / Glimmer of Shock - 電撃の煌めき 
(BC) | No Running Allowed - 抜け駆け禁止 / Escape Prohibition - 逃亡禁止令 
RL | Nimble Step - 軽い足取り/ In High Spirits - 意気衝天 
 
Bad 
Big Lead - 大きなリード / Overwhelming Lead - 圧倒的リード

<!-- source: pages 230; headings: Mile Skills  -->
<a id="mile-skills-230-1"></a>

## Mile Skills 
Best for All 
Mile Straights - マイル直線○ (do not double circle) 
Mile Corners - マイルコーナー○ (do not double circle) 
Rival Spirit - 負けん気 / Big Sister Disposition - 姉御肌 
Acceleration - アクセラレーション / Accel Full Throttle! - アクセル全開！ 
 
Others 
R | Speed Eater - スピードイーター / Speed Greed - スピードグリード 
(RL) | Positive Planning - 積極策 / Ruler of Mile - マイルの支配者 
RL | Shift Gears - ギアシフト / Gear Change - ギアチェンジ 
BC | Progress Peek - 展開窺い / Wisdom Eye - 慧眼 
BC | Sufficient Spirit - 気合十分 / Unstoppable Force - 破竹の勢い 
(BC) | Opener - 布石 / Battle Formation - 布陣 
(BC) | Updraft - 上昇気流 / Big Strides - 豪脚 
<!-- source: pages 230; headings: Medium Skills  -->
<a id="medium-skills-230-1"></a>

## Medium Skills 
Best for All 
Medium Distance Straights - 中距離直線○ (do not double circle) 
Medium Distance Corners - 中距離コーナー○ (do not double circle) 
Hawkeye - ホークアイ / Clairvoyance - 千里眼 
Light Step - 軽やかステップ / Miracle Step - 神業ステップ 
 
Bad for All 
Gentle Whisper - ささやき / Charming Whisper - 魅惑のささやき 
Stand Your Ground - 食い下がり / To Victory! - 勝利への執念 
 
Others 
RL | Uptempo - テンポアップ / Killer Tune - キラーチューン 
B | Fighting Spirit - 闘争心 / Talking Big - 気炎万丈 
BC | Inazuma Step - イナズマステップ / Lightning Step - ライトニングステップ 
BC | Tumbling Forward - 前のめり 
(B)C | One Chance - ワンチャンス / Rise From the Ashes - 起死回生 
(R) | Bright Future - 前途洋々 / Trailblazer - 切り開く者 
(BC) | Binding Chains - 束縛 / Monopolizer - 独占力 
L(B) | All That There Is - ありったけ / Prepared to Die - 決死の覚悟

<!-- source: pages 230; headings:   -->
<a id="source-heading-230-1"></a>

<!-- source: pages 231; headings: Long Skills  -->
<a id="long-skills-231-1"></a>

## Long Skills 
Best for All 
Long Distance Straights - 長距離直線○ (do not double circle) / Flash of Wind - 烈風一閃  
Long Distance Corners - 長距離コーナー○ (do not double circle) 
Smoke Screen - 目くらまし / Conjurer - 奇術師 
Press the Attack - 追い上げ / Tempestuous Pressure - 怒涛の追い上げ 
Deep Breaths - 深呼吸 / Cooldown - クールダウン 
Pass Expert - パス上手 / VIP Pass - VIP顔パス 
King of the Castle - 内弁慶 / Intrinsic Experience - 内的体験 
#1 Horsegirl In Japan - 日本一のウマ娘 
 
Bad 
Backup Belly - 別腹タンク / Fight or Flight - 火事場のバ鹿力 
 
Others 
(B)C | Stamina Eater - スタミナイーター / Stamina Greed - スタミナグリード 
(R) | Keep the Lead - リードキープ / Vanguard’s Wisdom - 先陣の心得

<!-- source: pages 232; headings: Uma Racing Strategies  -->
<a id="uma-racing-strategies-232-1"></a>

# Uma Racing Strategies 
There are four different strategies in the game, five if you count Great Escape (Oonige) which is 
a subset of Runner. These mostly dictate what parts of the race your uma tries the hardest in. 
 
 
Strategy 
Opening Leg 
■□□□□□ 
Middle Leg 
□■■■□□ 
Final Leg 
□□□□■■ 
Great Escape 
★★★★★ 
★★☆☆☆ 
★☆☆☆☆ 
Runner 
★★★★☆ 
★★★☆☆ 
★★☆☆☆ 
Leader 
★★★☆☆ 
★★★★☆ 
★★★☆☆ 
Betweener 
★★☆☆☆ 
★★★★☆ 
★★★★★ 
Chaser 
★☆☆☆☆ 
★★★★★ 
★★★★★ 
 
For exact numbers, see the Phase Multipliers section below. 
 
During the first half of the race, the umas participate in a dark ritual known as “Position Keep.” 
Each strategy has a position they want to maintain relative to the 1st Runner. If they fall out of 
that position, they’ll speed up to return to it (Pace Up mode), and if they get too far ahead, they’ll 
slow down to return to it. (Pace Down mode) 
 
The numbers are in meters, but the ones lower than -3 will scale based on the track’s length. 
Great Escape acts the same as Runner, but they won’t slow down until they’re 17.5m ahead of 
2nd, which would make the graph very wide. 
 
Since the strategies all base their position off the 1st Runner, the better the uma in 1st is, the 
faster everyone else will run, dictating the pace. The better they are, the less likely Pace Down 
is, and the more Stamina is needed to finish the race. There is an exception: 
1) No Runner in the race. In this case, the Leader who takes 1st will ignore Position Keep 
and start acting like a Runner, with everyone else basing their positions off them. If there 
are no Leaders too, then a Betweener, etc.

<!-- source: pages 233; headings: Phase Multipliers  -->
<a id="phase-multipliers-233-1"></a>

## Phase Multipliers 
During each phase, there’s a multiplier on the uma’s speed and acceleration based on her 
strategy. 
 
Speed 
Opening Leg 
■□□□□□ 
Middle Leg 
□■■■□□ 
Final Leg 
□□□□■■ 
Great Escape 
1.063 
0.962 
0.95 
Runner 
1 
0.98 
0.962 
Leader 
0.978 
0.991 
0.975 
Betweener 
0.938 
0.998 
0.994 
Chaser 
0.931 
1 
1 
 
 
Acceleration 
Opening Leg 
■□□□□□ 
Middle Leg 
□■■■□□ 
Final Leg 
□□□□■■ 
Great Escape 
1.17 
0.94 
0.956 
Runner 
1 
1 
0.996 
Leader 
0.985 
1 
0.996 
Betweener 
0.975 
1 
1 
Chaser 
0.945 
1 
0.997

<!-- source: pages 234; headings: Races  -->
<a id="races-234-1"></a>

# Races 
<!-- source: pages 234; headings: How do they work?  -->
<a id="how-do-they-work-234-1"></a>

## How do they work? 
 
Here’s an example image of a simple track from the simulator, of a Betweener uma in the Ibis 
Summer Dash race. The blue line is the uma’s current speed. 
 
There are four phases of a race, but for the most part we can combine the last two. These 
phases are: the Opening Leg, which lasts for the first 1/6th; the Middle Leg, which lasts for the 
next 3/6ths; the Final Leg, which is the next 1/6th; the Last Spurt, which is the final 1/6th. Skills 
refer to these phases, for example, Switch-up Pro triggers in the Final Leg, and Heart and Soul 
triggers in the Last Spurt. 
 
Each uma has a target speed during each phase. For the formulas, check the Technical Doc 
linked below. For the most part, you can simply know that umas will run faster in each phase, 
except for Runners who run slower in the Middle Leg than the Opening Leg. The Final Leg and 
Last Spurt use the same numbers, so they can be considered as one phase. 
 
Before the Final Leg, your Speed stat doesn’t affect your target speed. Only Wisdom affects it 
slightly. In the Final Leg, after your uma begins her spurt, both Speed and Guts affect your 
speed. The spurt is when your uma starts spending all her energy to try to finish the race. 
 
When you’re not at top speed, you’re accelerating. Power affects how fast you accelerate. Umas 
start out stationary at the start of the race, then accelerate to their Opening Leg speed. They 
then accelerate to the Middle Leg speed once that phase starts, and then to their Final Leg 
speed when that starts. If your uma doesn’t start her spurt immediately when the Final Leg 
starts, she’ll later accelerate to her spurt speed. During these periods, Acceleration skills are 
useful, but outside of them, Acceleration skills are useless. The reverse is also true. Speed skills 
are useless while accelerating, though they can last beyond the acceleration, and if they last 
into the accel, then your starting point is raised, saving time. (see Spurt Speed Carry-over)

Your uma’s speed in the final leg is affected by her remaining HP. When the Final Leg starts, 
she will decide how fast to run and when to start running fast based on that HP, with higher 
Wisdom making her do more optimal decisions. Let’s see a chart with a late spurt to see the 
implications. 
 
This uma lacks the required Stamina for the track, so she had to delay her spurt. The red lines 
in the graphs show when they decide to start their spurt. The dip in the speed at the end is what 
happens when an uma runs out of HP: their speed quickly drops. If your uma is severely lacking 
in HP, she might not spurt at all, making your Speed stat useless. 
 
If an uma uses a recovery during the last two phases, she’ll reconsider her strategy and might 
alter it. Here’s an example. (The blue recovery line is covering the red spurt start line) 
 
In the above graph, the uma didn’t have enough HP remaining to start her spurt immediately. 
However, the Breath of Fresh Air recovery triggered, restoring 5.5% of her HP. With the 
newfound HP, she decided to start her spurt right then. This isn’t as optimal as having the 
recovery trigger earlier. As you can see, there’s a plateau before the recovery, where she wasn’t 
accelerating. If the recovery had triggered earlier, she would have been accelerating all the time, 
like in the first graph. But, it’s still better than in the second graph.

To show the impact of acceleration skills, let’s look at a well-timed Sprint Turbo. 
 
In the very first graph, the uma spent around half of the Last Spurt phase at top speed. In this, 
it’s more like 80-90%. Acceleration skills are very powerful when they work and the meta tends 
to revolve around them for this reason. 
 
There are some other features of tracks. 
 
Corners: If you remember your high school math classes, the circumference of a circle is Pi * 2 
* radius. That means that, the closer you are to the inside of the corner, the less distance you 
have to run. Umas will naturally move inside for this reason. As a consequence, it’s harder to 
pass someone on a corner, as you have to run a bit more distance than them by going around. 
Note that each capsule-shaped track has four corners, not two. 
 
Uphills: It’s harder to run uphill. Umas will slow down when running uphill, though the higher 
their Power, the less they slow down. Power becomes more important if there are many uphills. 
 
Downhills: It’s easier to run downhill, but only if you know how. While running downhill, umas 
have a chance, based on their Wisdom, to get a speed boost and use less HP. On tracks with 
long downhills, this makes it so high Wisdom umas have lower Stamina requirements, as well 
as getting a lot of bonus speed. Wisdom becomes more important if there are many downhills. 
 
Final Corner: The final corner is what it says on the tin. It’s the last corner of the race. On the 
final corner, the umas will begin to spread out, which helps avoid blocking in the spurt. 
 
Final Straight: The final straight is the straight that comes after the final corner. There must be 
a corner for there to be a final straight. On Ibis Summer Dash, the track we were looking at, 
there is no corner, and therefore, no final straight.

<!-- source: pages 237; headings: Gate Blocks  -->
<a id="gate-blocks-237-1"></a>

## Gate Blocks 
There are eight gate blocks in a race that the umas start in. If there are more than eight umas, 
then multiple umas will go into some blocks, starting from the outside. 
 
For example, in CM where there are 9 umas, there are two umas in block 8. In the biggest 
races, where there are 18 umas, there are three umas in blocks 7 and 8 and two in the rest. 
Stadium has twelve umas, so there are two in blocks 5~8. 
 
This adjusts the activation chance of some skills. For example, one might think that Lucky 
Seven is a 1/8 chance, but in CM, it’s 1/9, and in the biggest races, it’s 3/18 or 1/6. Outer Gate 
benefits from this quite a bit, being 4/9 in CM and 8/18 in large races, while Inner Gate is 3/9 
and 6/18 respectively. 
 
In Stadium, Lucky Seven is 2/12, Outer Gate is 6/12, and Inner Gate is 3/12. 
<!-- source: pages 237; headings: Secret Stat Checks  -->
<a id="secret-stat-checks-237-1"></a>

## Secret Stat Checks 
There are secret stat checks on some courses. You will get a +5% speed bonus per 300 in said 
stat. There’s a list of these here 
https://twitter.com/umamusu_reveng/status/1377628403403272192. These aren’t mentioned in 
game and have never been officially alluded to, so you can only rely on third party sites for the 
information. 
 
Stat 
Speed Gain 
1~300 
+5% Speed stat 
301~600 
+10% Speed stat 
601~900 
+15% Speed stat 
901+ 
+20% Speed stat 
    * When there are two, the gain is halved for each 
<!-- source: pages 237; headings: Technical Information  -->
<a id="technical-information-237-1"></a>

## Technical Information 
Refer to this doc, written by KuromiAK, for the nitty gritty details of how racing works: 
https://docs.google.com/document/d/15VzW9W2tXBBTibBRbZ8IVpW6HaMX8H0RP03kq6Az7X
g/edit

## Source links

- <https://gametora.com/umamusume/skills>

- <https://docs.google.com/spreadsheets/d/12a50a7qNib2v8j1XTPrAb26iDQ5LrK9tBd0Stzz99Yk/edit#gid=0>

- <https://docs.google.com/spreadsheets/u/2/d/12a50a7qNib2v8j1XTPrAb26iDQ5LrK9tBd0Stzz99Yk/edit>

- <https://docs.google.com/spreadsheets/u/2/d/12a50a7qNib2v8j1XTPrAb26iDQ5LrK9tBd0Stzz99Yk/edit>

- <http://race.wf-calc.net/#/champions-meeting>

- <https://twitter.com/umamusu_reveng/status/1377628403403272192>

- <https://docs.google.com/document/d/15VzW9W2tXBBTibBRbZ8IVpW6HaMX8H0RP03kq6Az7Xg/edit>

- <https://docs.google.com/document/d/15VzW9W2tXBBTibBRbZ8IVpW6HaMX8H0RP03kq6Az7Xg/edit>
