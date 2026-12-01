# Gemini prompts: Hims-style hero vials for the gym screens

Written Dec 1 2026 after Dourado shared screenshots of Hims and Hers product ads. Hims is the layout model only, never its claims.

## What the Hims pictures do that ours do not

- One or two vials, not a lineup. The vial is huge and often runs off the edge of the frame.
- The vial is tilted or floating in the air, with a soft shadow on the floor below. That angle reads as motion and stops the eye.
- One flat color field behind it, a single color from the brand, with a soft glow.
- Close and low camera, so the label name reads from far away.
- Very few words, and the words sit in the empty space the photo leaves.

Our photos are all upright lineups shot straight on, so code cannot turn them into this look. It needs new pictures.

## How to run it

1. Open Gemini and pick the image model.
2. Upload two files: `assets-in\products\studio\tirzepatide.jpg` so Gemini copies our real vial and label, and `brand\velacore-brand-card.png` for the colors.
3. Paste the style block, then one shot below. Ask for 16 by 9.
4. Make 3 or 4 tries. Keep one only if every word on the label is spelled right.
5. Save the largest size it offers and drop the files in `assets-in\gym\` with the names given. Then tell Vale "build the hero gym ads".

## Style block, paste first

Product photograph for a telehealth brand ad, 16 by 9 landscape. Copy the vial in the uploaded photo exactly: clear glass, dark green flip-off cap with a silver crimp, a dark green label band with the white helix logo and VELACORE HEALTH, and a white label below it with the program name and the small lines FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, Rx ONLY. Nothing else on the label. A seamless pale mint background, hex EEF5F1, fading to a soft white glow behind the vial. Soft studio light from the upper left, photoreal, crisp label type. The left 55 percent of the frame is empty mint backdrop with nothing in it, kept free for words. No people, no hands, no syringes, no gym, no props, no text anywhere outside the label.

## Shots, one per run

Hero one, file `hero-tirzepatide-float.png`
One Tirzepatide vial floating in the air on the right side of the frame, tilted about 20 degrees to the right, filling about 80 percent of the frame height, with a soft blurred shadow on the floor below it. Label text must read exactly: VELACORE HEALTH / Tirzepatide / FOR PRESCRIPTION USE ONLY / PRESCRIPTION COMPOUNDED / Rx ONLY.

Hero two, file `hero-glp-pair.png`
Two vials close to the camera on the right side, seen from slightly below: Semaglutide in front and tilted a little left, Tirzepatide behind it and tilted a little right, overlapping, the front vial so large its base runs off the bottom edge of the frame. Label text must read exactly on each: VELACORE HEALTH / Semaglutide, and VELACORE HEALTH / Tirzepatide, each with FOR PRESCRIPTION USE ONLY / PRESCRIPTION COMPOUNDED / Rx ONLY.

Hero three, file `hero-glp-trio-float.png`
Three vials floating on the right side at different heights and angles, each tilted a different way between 10 and 25 degrees, the middle one largest and closest, soft shadows on the floor. Labels, left to right: Microdosing GLP-1, Tirzepatide, Semaglutide, each with VELACORE HEALTH above and FOR PRESCRIPTION USE ONLY / PRESCRIPTION COMPOUNDED / Rx ONLY below.

## Rules that still apply

- Only the approved names on any label. The fine print with the illustration note stays on every ad.
- vc-reviewer passes every finished ad before it goes to the gym.
