# Image and video queue, Nov 16 2026

Nov 30 2026: the label no longer carries 503A COMPOUNDING PHARMACY. Every prompt below that names 503A is history; new label prompts come from docs/image-brief.md and the label artwork in brand/label/.

The running list of what still has to be made or changed, in the order we will do it. Dourado runs Gemini; Vale picks up each download from the Downloads folder, checks it and files it. One item at a time. Tick an item off here when it passes.

Gemini video and image credits reset at 9:21 PM on Nov 16. Video gave two clips per window last time, so the two clips go first.

## Nov 19: price box product shots, no marble

Dourado, Nov 19: the price box picture on phones should show the whole product with no marble, just a soft shadow under it, the way Hims shows its products. Seven images, one per chat, in this order: tirzepatide, semaglutide, microdosing, nad, glutathione, sermorelin, semaglutide-oral. For each, start a new chat, Images on, aspect ratio 3:4, and attach that product's current photo from `assets-in\products`, for example `tirzepatide.jpg`. Save each download in Downloads as Gemini names it. Vale checks every label line enlarged, files it as `assets-in\products\studio\<name>.jpg` and `tools/make_thumbs.py` builds the price box picture from it. Nothing goes live before vc-reviewer.

Done, all seven: Tirzepatide, Semaglutide, Microdosing GLP-1, NAD+, Glutathione, Sermorelin and Semaglutide oral, all passed the label check Nov 19 and 20. NAD+ took three tries: the plain prompt left the marble, a follow-up broke the 5 in 503A, and what worked was a new chat that swapped only the name on the approved Semaglutide studio photo. Glutathione passed first try with the same name swap. Sermorelin took two tries: the first had a rounded 5 in 503A; adding "the 5 in 503A must keep its flat top bar" fixed it. Semaglutide oral passed first try with two attachments: the bottle photo, then the approved Semaglutide studio photo as the scene reference only. Hidden, not on the site: Sexual Health studio shot passed Nov 20 as a vial, which fits the single-dose vials in the proposal, made by a name swap on the approved Semaglutide studio photo with the line in helix blue and only FOR PRESCRIPTION USE ONLY kept, since OpenLoop has not said in writing whether these items are compounded; filed as assets-in/products/studio/_hold-sexual-health.jpg. A first try from the marble bottle broke the H in HEALTH. Women's HRT passed first try Nov 20 on the approved oral bottle, plum line, same one fine print line; filed as assets-in/products/studio/_hold-womens-hrt.jpg. Both hidden shots stay off the site until OpenLoop's written product list, and may be redone to match the real forms. Nov 20: six-vial studio group shot made from the six approved studio vials attached in order; every name, 503A and Rx ONLY passed, but HEALTH on the Sermorelin vial read MEALTH. A follow-up asking Gemini to fix only that word broke the fine print on all six, SOSA for 503A and N+ for Rx, so it was rejected. On Dourado's OK to Vale's recommendation, Vale copied the clean final H of the same word over the bad first letter, a 12 by 13 pixel patch. Files: assets-in/products/studio/_group-six-gemini-original.jpg and _group-six-patched.jpg. Lesson: after one bad letter in a multi-label shot, patch it; do not ask Gemini to fix it in the same chat. Nov 20, Dourado chose the studio look for the whole site. Done by Vale without Gemini: main product photos, menu label close-ups, form tiles and the home Tirzepatide card from the studio shots; the Not sure card square from the patched group shot; goal-hormone by widening the Sermorelin studio shot with mirrored plain margins. Made in Gemini Nov 20 by attaching the approved studio shots, all passed: goal-weight and goal-vitality first try; learn-sema-tirz on the second try after SOSA for 503A, the fix was spelling out the digits in the prompt; learn-microdosing first try, cut to 16:9 top and bottom since mirrored margins kinked its curved horizon. learn-forms made Nov 20 on the second try: the first had 505A on two labels and a broken HEALTH on two; adding HEALTH spelled letter by letter and the third character of 503A is the digit 3, never a 5, fixed it. Every product picture on the site is now in the studio look. Marble originals kept as _marble- files in assets-in/lifestyle.

```
Edit the attached photo. Keep the vial exactly as it is: the same glass, the same deep pine green cap with its silver crimp, the same label, the same size, the same angle and the same daylight from the upper left. Remove the white marble riser and the marble tabletop completely. Stand the vial directly on a seamless, very light, warm white studio surface that curves up into the same soft mint to white background, with no visible horizon line. Add one soft, natural contact shadow directly under the base of the vial, fading gently toward the lower right, like a clean studio product photograph. Keep the vertical 3 by 4 framing with the vial centered and about 60 percent of the frame height, with even space above and below it.

Keep every word on the label exactly as it is, word for word: the VELACORE HEALTH logo, the product name, FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, 503A COMPOUNDING PHARMACY, and Rx ONLY in its outlined pill. Add no other text anywhere. Exactly one vial. No riser, no marble, no props, no hands, no water, no reflections of other objects.
```

For `semaglutide-oral.jpg`, use the same prompt with "vial" changed to "bottle" in every place, and "deep pine green cap with its silver crimp" changed to "flat pine child-resistant cap".

Reject if any label word is misspelled, if 503A has a malformed 5, if any marble is left, if the shadow floats away from the base, or if the product changed shape or color.

## Where it stands at the end of Nov 16

Every Gemini item below was made and passed Vale's check on Nov 16. The prompts stay here as the record of what worked.

- Item 1, opening clip: done, first run. In the video as `clips/clip1.mp4`.
- Item 2, clip 5: done, first run.
- Item 3, clinician photo: done. On the local site in step 2, mirrored at Dourado's request so she faces the patient photo. Two points for vc-reviewer: her face shows in profile, and blurred medicine bottles sit in the cabinet behind her.
- Item 4, clinician in motion: done, first run. In the video as `clips/clip6.mp4`.
- Item 4b, six-vial group shot: done on the third image. The edit prompt below failed, it kept five vials and misspelled the small print. What worked was a fresh image from six separate vial photos; that prompt is in the Nov 16 chat and should be copied into `docs/gemini-prompts.md`. Gemini then fixed one misspelled HEALTH and Vale patched the other by copying the word from the Tirzepatide vial. Tell vc-reviewer about the patch. On the local home page hero and in the video closing scene.
- Item 5, wide Sermorelin: done, cropped tighter by Vale so the vial matches the other tiles. On the local home page as the Hormone support tile.
- Item 6, NAD+ vial on marble: done. Filed as `assets-in/products/nad-marble.jpg`, not on the site yet.

Nothing from this session is live. Nothing is pushed. vc-reviewer has seen none of it.

## The Nov 17 push set, in this order

All four made, checked and vc-reviewer PASS on Nov 17: A, B, C and D. Step 4 needed a second try.

Dourado, Nov 17: get all the images done before the next push. Glutathione was redone and passed review the same morning. Four left. Save each download in Downloads as Gemini names it; Vale finds it, checks every label line enlarged, files it and places it. Each one goes through vc-reviewer before the push.

### A. Microdosing GLP-1 oral dropper, replaces the placeholder in the Tired of needles section

New chat, Images on, Aspect ratio 3:4. Attach, in this order: `nad-oral-marble.jpg`, then `microdosing-marble.jpg`, both from `assets-in\products`.

```
Edit the first attached photo. Keep the scene exactly the same: the same white marble riser, the same pale marble tabletop, the same soft mint wall fading to white, the same daylight from the upper left, the same soft shadow, the same camera height and the same vertical 3 by 4 framing. Keep the bottle the same shape and size, with the same ribbed deep pine green cap and the same white dropper bulb.

Change only three things. One: make the bottle glass clear warm amber brown pharmacy glass. Two: change the product name on the label from NAD+ to Microdosing GLP-1, set on two centered lines, Microdosing on the first line and GLP-1 on the second, in the same serif font, weight and color as NAD+, spelled exactly as on the label in the second attached photo. Three: change the violet line under the dark green band and the short violet dash under the name to jade green, color 0C8F72, exactly as on the label in the second attached photo.

Keep every other word on the label exactly as it is, word for word: the VELACORE HEALTH logo, FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, 503A COMPOUNDING PHARMACY, and Rx ONLY in its outlined pill. Add no other text anywhere. Exactly one bottle. No other objects, no hands, no pills, no syringe, no needle.
```

Reject if any label word is misspelled, if 503A has a malformed 5, or if the glass is not amber.

### B. NAD+ vial, redone to match the set

Why: the NAD+ vial on the site is the earlier marble photo, cropped; its riser and vial shape differ from Tirzepatide, Semaglutide, Microdosing and Glutathione.

New chat, Images on, Aspect ratio 3:4. Attach, in this order: `tirzepatide-marble.jpg`, then `semaglutide-marble.jpg`, both from `assets-in\products`.

```
Edit the first attached photo. Keep everything exactly the same: the same vial, the same deep pine green cap and silver crimp, the same marble riser, tabletop, mint wall, light, shadow, camera height and framing, and every word of the label in the same place and font.

Change only two things. One: change the product name on the label from Tirzepatide to NAD+, in the same serif font, size, weight and color, centered. Two: change the blue line under the dark green band and the short blue dash under the name to violet, exactly the violet used on the label in the second attached photo.

Keep every other word exactly as it is: the VELACORE HEALTH logo, FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, 503A COMPOUNDING PHARMACY, and Rx ONLY in its outlined pill. Add no other text anywhere. Exactly one vial, no other objects.
```

### C. Sermorelin vial, redone to match the set

Same as B, same two attachments, same prompt with Sermorelin in place of NAD+.

### D. Step 4 support photo for How it works

Try 1 rejected Nov 17: a third arm and hand, a cluttered room, pictures on the floor. Dourado wants a happy medium between the Hims framing and our brand, people in their late twenties to late thirties, somewhat attractive. Try 2, new chat, Images on, 4:3, nothing attached:

```
Photoreal candid photograph, horizontal 4 by 3, editorial lifestyle style, like a real quiet moment at home, not a stock photo. A naturally good-looking man about 32, well groomed, short dark hair, light stubble, an approachable everyday face, ordinary healthy build, not a model, wearing a plain deep pine green crewneck sweater. He sits on a light linen sofa in a calm, bright, minimal living room. He holds his phone in both hands in front of his chest, typing a short message with his thumbs, a small easy smile, looking down at the phone. Exactly two arms and two hands, both on the phone, natural fingers, nothing resting on the sofa back.

Frame him from the knees up, slightly off center to the right, filling about half the frame. Behind him a smooth plain white wall with soft pale mint daylight on it, one tall green plant softly out of focus on the left, and one pale mint cushion beside him. Lots of clean empty wall space. Nothing on the floor, no shelves, no clutter, no pictures or frames on the walls, no books, no papers, no table.

Soft cool morning daylight from a large window on the left, gentle shadows, true skin tones with natural texture, no retouched or glamour look, shallow depth of field, calm and uncluttered. The phone screen faces away from the camera and shows nothing readable. No logos, no text anywhere, no watch, no coffee mug, no medical items, no pills, no needles, no scale.
```

Reject if: any extra or missing arm, hand or finger, any readable text, clutter, a model or fitness look, or a face that reads as a known person.

### E. Semaglutide oral, asked by Dourado Nov 17

Done Nov 17 on the fourth prompt: two semi-translucent mint green prescription vials, one on its side with tablets spilled. Replaced Nov 18 2026 by one standing vial, see I3 below; the two-vial photo is kept as `_prev-semaglutide-oral-two-bottles.jpg`. Filed as `semaglutide-oral.jpg`, site copy `public/images/products/semaglutide-oral.webp`, not placed on any page yet.

The written proposal prices Semaglutide oral and gives 5 or 10 mg a day, but not the form. Dourado thinks it is a tablet, so it is drawn as a closed white pill bottle per BRAND.md section 6, no loose pills shown. Still to confirm with OpenLoop; the question is in `docs/openloop-email-draft.md`. Not placed on the site until Dourado adds Semaglutide oral as an offering.

New chat, Images on, Aspect ratio 3:4. Attach `semaglutide-marble.jpg` from `assets-in` then `products`.

```
Edit the attached photo. Keep the scene exactly the same: the same white marble riser, the same pale marble tabletop, the same soft mint wall fading to white, the same daylight from the upper left, the same soft shadow, the same camera height and the same vertical 3 by 4 framing.

Replace the glass vial with one closed white pharmacy pill bottle of the same height, made of smooth matte white plastic, round, with a ribbed deep pine green screw cap. Move the label from the vial onto the bottle exactly as it is, word for word, in the same layout and fonts: the dark green band with the VELACORE HEALTH logo, the violet line, Semaglutide, the short violet dash, FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, 503A COMPOUNDING PHARMACY, and Rx ONLY in its outlined pill. The label wraps the bottle front, sharp and readable.

Add no other text anywhere. Exactly one bottle, closed. No loose pills, no tablets, no other objects, no hands, no syringe, no needle.
```

Save the download; Vale files it as `semaglutide-oral.jpg`.

Try 2, Dourado's idea Nov 17: two bottles, one standing, one on its side with a few tablets spilled, gentle. This bends BRAND.md section 5, no props in product shots, which is our own rule, not a LegitScript rule; vc-reviewer decides before it goes on the site. Tablets plain white, no imprint, so nothing looks like a brand-name drug.

```
Edit the attached photo. Keep the scene exactly the same: the same pale marble tabletop with soft gray veining, the same soft mint wall fading to white, the same daylight from the upper left, the same soft shadows, the same camera height and the same vertical 3 by 4 framing.

Replace the vial with two identical closed white pharmacy pill bottles made of smooth matte white plastic, round, each with a ribbed deep pine green screw cap. The first bottle stands upright on the white marble riser, label facing the camera. The second bottle lies on its side on the marble tabletop in front of the riser and slightly to the right, its cap off and resting beside it, with five or six small plain round white tablets spilled gently out of the opening in a short, tidy line. The tablets are plain with no markings, letters or numbers.

Both bottles carry the label from the attached photo exactly as it is, word for word, in the same layout and fonts: the dark green band with the VELACORE HEALTH logo, the violet line, Semaglutide, the short violet dash, FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, 503A COMPOUNDING PHARMACY, and Rx ONLY in its outlined pill. The standing bottle's label is sharp, centered and fully readable.

Calm, clean, premium studio product photography. Add no other text anywhere. No other objects, no glass of water, no hands, no syringe, no needle.
```

## Next set, asked by Dourado Nov 17 afternoon

### F. NAD+ nasal spray in amber

Dourado: every liquid bottle uniform in the dark amber glass of the Microdosing dropper. New chat, Images on, 3:4. Attach `nad-nasal-marble.jpg` first, then `microdosing-oral.jpg`, both from `assets-in` then `products`.

```
Edit the first attached photo. Keep everything exactly the same: the same bottle shape and size, the same white nasal spray pump and nozzle, the same ribbed deep pine green collar, the same marble riser, tabletop, mint wall, light, shadow, camera height and framing, and every word of the label exactly as it is, word for word, in the same place and font, with the same violet lines.

Change only one thing: make the bottle glass the same clear warm amber brown pharmacy glass as the bottle in the second attached photo.

Add no other text anywhere. Exactly one bottle, no other objects.
```

Save; Vale files it over `nad-nasal-marble.jpg`, keeping the clear one as `_prev-nad-nasal-clear.jpg`.

### G. NAD+ oral dropper in amber

Same as F, attach `nad-oral-marble.jpg` first, then `microdosing-oral.jpg`, and in the prompt say the same white dropper bulb in place of the spray pump.

### H. Clinician photo for the home page clinician block

Why: the block "Licensed clinicians in every state" shows the logo mark. Dourado wants a picture that says it. A clinician on a video visit, seen over the shoulder, face out of frame, nothing readable, per the house rule in `docs/gemini-prompts.md` section 8; the reviewer flagged that certificates and credentials imply a real person, so none here. New chat, Images on, 4:5, nothing attached.

Version 2, Nov 17 2026, Dourado asked for every detail of the anatomy and the room spelled out:

```
A photoreal editorial photograph, vertical 4 by 5 frame, shot on a full-frame camera with a 50 mm lens at f/2.8, natural and calm, like a quiet moment from a modern clinic brochure. Not an illustration, not a 3D render.

THE PERSON
One clinician only, a man or woman in their early thirties, seen from behind and slightly to the right, an over-the-shoulder view. The camera sits just behind the right shoulder at seated eye height. The head is cropped out at the top of the frame at about the jawline, so no face, no ear, no eyes are visible; at most a little short neat hair at the nape of the neck. The person sits upright and relaxed on a simple white desk chair, facing the laptop straight on.

Clothing: a crisp, well-fitted white clinic coat with natural soft folds at the elbow and shoulder seam, worn open over deep pine green scrubs. A classic stethoscope in matte black rests around the back of the neck, both ends hanging evenly down the front of the chest. No name badge, no embroidery, no pen with a logo, no lanyard.

Anatomy, follow exactly: one human body with exactly two arms and two hands, both attached naturally at the shoulders. The right arm is nearest the camera: the upper arm hangs relaxed from the shoulder, the elbow is bent at a comfortable angle, and the right forearm rests along the desk edge. The right hand lies on the desk beside the laptop, palm down and relaxed, with exactly five fingers, a thumb and four fingers, with natural knuckles, short clean natural nails, and realistic skin texture with fine creases. The left arm is mostly hidden by the body; only the left hand shows, resting lightly on the far side of the laptop keyboard, palm down, exactly five fingers, the thumb toward the camera. No third hand, no extra fingers, no fused or bent-backward fingers, no floating hands, no arms coming from behind the chair. Both wrists bend naturally. Sleeves end cleanly at the wrists. No ring, no watch with a readable face.

THE DESK
A plain white matte desk with a thin light oak edge, clean and nearly empty. On it: a slim silver laptop, open, centered slightly left of the frame and angled a little toward the camera; a small white ceramic mug of coffee to the right of the laptop with a faint curl of steam; one closed pale gray notebook lying flat under the right hand's fingertips. Nothing else on the desk. No papers with writing, no phone, no pill bottles, no vials, no medical equipment.

THE LAPTOP SCREEN
The screen is softly out of focus because of the shallow depth of field. It shows a video call window with soft white and pale mint tones and the warm blurred shape of a person on the other end, too soft to see any facial features. No readable words, numbers, buttons, icons, logos or interface text anywhere on the screen.

THE ROOM
A bright, minimal, modern consultation office, calm and uncluttered. Behind the desk a smooth plain white wall with a very soft pale mint tone where the daylight falls, lots of empty space above the laptop. To the left, out of frame, a large window; its light falls across the desk in a soft wide band. In the right background, softly blurred, one small potted green plant with a few broad leaves in a plain white pot sitting on a low white shelf. The floor is not visible. Nothing hangs on the walls.

LIGHT AND COLOR
Cool, soft morning daylight from the left, gentle shadows to the right, no harsh highlights, no lamps, no glow. The palette is white, pale mint, deep pine green and the light oak edge, with the green plant as the one touch of fresh color. Shallow depth of field: the shoulder, the coat fabric and the right hand are crisp; the laptop screen and the background fall off into a soft blur.

DO NOT INCLUDE
No face, no profile, no ear, no eyes. No second person in the room. No certificates, diplomas, frames, posters or art on the walls. No name badge, no ID card, no lanyard. No readable text, letters, numbers or logos anywhere in the image, including on the laptop lid. No pills, syringes, needles, vials, scales, tape measures or medical charts. No clutter, no cables in view, no bookshelves full of books. No extra limbs, no extra fingers, no distorted hands.
```

Save; Vale files it as `assets-in/lifestyle/clinician-call.jpg`.

Done Nov 17 2026, first run of Version 2. Accepted with the back of the head, one ear and the jawline showing, which the prompt excluded and the Nov 16 house rule allows. The person on the laptop screen wears a white coat, and the screen shows blurred call buttons; nothing is readable. vc-reviewer PASS. On the home page clinician block. The AI line under it came off Nov 17 afternoon at Dourado's request. If it is ever redone: scrubs in a neutral navy or gray instead of pine, so they never read as a Velacore uniform, and the person on the screen in casual clothes.

## Gemini, in this order

### 1. Opening clip, replaces clip 1

Why: the opening shows beads floating and does not match "if peptides sound complicated". The new clip goes from a tangle to four calm beads.

New chat, video.

```
One continuous shot, no cuts. At the start, a dense, tangled cluster of many long chains of small translucent glass spheres fills the center of the frame, knotted and overlapping like a loose ball of beaded string, turning very slowly. For the first three seconds it stays tangled and complex. Then, slowly and gracefully, the tangle loosens and the chains drift apart and fade softly out of focus toward the edges of the frame. By six seconds only four larger translucent glass spheres remain, floating calmly in one evenly spaced horizontal row across the center of the frame, each a slightly different soft color: mint, jade green, pale aqua, soft green. For the last three seconds the four spheres hold still in their row, glowing very gently, in sharp focus. All spheres stay soft mint, jade green or pale aqua, with no warm, orange, pink or yellow glow. Background: a clean bright pale mint and white room, softly out of focus, with faint diffused window light. Style: photoreal scientific 3D visualization, macro scale, soft diffused daylight, shallow depth of field, very slow gentle camera drift, calm, serene and reassuring, smooth and unhurried motion. No text, no letters, no labels, no numbers, no people, no hands, no syringes, no needles, no pills, no logos. 16 by 9 landscape, 8 seconds.
```

### 2. Clip 5, the Messenger clip

Why: the Messenger section of the video is still blank.

New chat, video.

```
One continuous shot, no cuts. Close macro view of the surface of a cell, shown as a smooth, softly glowing, frosted glass-like pale mint curved surface filling the lower third of the frame. One small smooth cup-shaped receptor made of the same frosted pale mint glass rises from the center of the surface, open at the top. A short chain of exactly four translucent glass spheres, joined end to end by short thin clear glass links like beads on a string, drifts slowly down from the top of the frame during the first four seconds. It settles gently and snugly into the cup of the receptor and stays there. Then one soft, slow ripple of cool pale aqua and white light spreads calmly outward across the cell surface from the receptor, and the scene holds still for the last two seconds. The chain stays one unbroken line of four spheres the whole time: no spheres detach, no spheres merge, no extra chains, no extra receptors. All spheres stay soft mint, jade green or pale aqua. All light stays cool white and aqua, with no warm, orange, pink, red or yellow glow, no sparks, no flashes, no bursts. Background: a clean bright pale mint and white space, softly out of focus. Style: photoreal scientific 3D visualization, macro scale, soft diffused daylight, shallow depth of field, very slow gentle camera drift, calm, serene and reassuring, smooth and unhurried motion. Nothing fleshy, veiny or organic looking. No text, no letters, no labels, no numbers, no people, no hands, no syringes, no needles, no pills, no logos. 16 by 9 landscape, 8 seconds.
```

### 3. Clinician photo, replaces `step-clinician`

Why: Dourado, Nov 16: the current photo reads as a man at home with a laptop and a coffee. It needs to read as a clinician's office, official but still warm. It is used on the site in the steps section and in the video under the closing line.

New chat, Images on, Aspect ratio 4:3, attach nothing.

```
Photoreal photograph, horizontal 4 by 3. A licensed clinician at work in a bright, modern medical office. The clinician is an adult in their forties wearing a clean white coat over deep pine green scrubs, with a stethoscope around the neck. They sit at a tidy white desk, seen from the side and slightly behind, looking down at a patient chart in a plain manila folder that lies open on the desk, one hand resting on the page and a pen in the other. The face is turned away from the camera and mostly out of frame, shown only from the jaw down. On the desk: a closed slim laptop, the folder, and nothing else. Behind the desk, softly out of focus, the room is clearly a clinic: a white wall with two framed certificates whose text is too blurred to read, a wall-mounted blood pressure cuff, a glass-front cabinet with neatly arranged plain medical supplies, and one small green plant. Large window with cool, soft morning daylight from the left. Colors: white and pale mint with one touch of pine green. Calm, professional, clean and welcoming. Natural skin with real texture, no glossy or airbrushed look, candid, nobody posing.

No coffee mug, no curtains, no sofa, no kitchen, no home furniture, no patient, no second person, no computer screen showing text, no readable text or logos anywhere, no name badge, no pills, no syringes, no needles, no scale, no tape measure.
```

Reject it if any hand has extra or missing fingers, if any readable text appears, or if the room still looks like a home.

### 4. Clinician in motion, for the closing line of the video

Why: Dourado, Nov 16: the closing line needs a moving picture that shows a clinician reviewing a health history, not a still photo. This animates the photo from item 3, so the site and the video show the same clinic. It uses a video credit; three clips came through in the last window, so it may have to wait for the next reset.

New chat, video. Attach the finished clinician photo from item 3.

```
Animate the attached photo into one continuous shot, no cuts. Keep everything exactly as it is in the photo: the same clinician in a white coat over pine green scrubs, the same desk, the same open patient chart, the same bright clinic room and the same soft morning daylight. The clinician calmly reads the chart, slowly turns one page, then writes a short note on the page with the pen. The movements are small, slow and natural. The camera pushes in very slowly toward the chart and the hands. The face stays turned away and out of frame the whole time. Both hands stay natural, with five fingers each, and never blur, melt or change shape. Nothing else in the room moves. Calm, professional and reassuring. No readable text anywhere, no letters appearing on the page, no patient, no second person, no pills, no syringes, no needles, no logos. 16 by 9 landscape, 8 seconds.
```

Save as `clip6.mp4`. Reject it if a hand distorts, if any readable text appears, or if the face turns to the camera.

### 4b. Six-vial group shot, replaces `hero-group`

Why: the group photo on the home page has five vials and is missing Glutathione. The new one is also the picture for the video's closing scene.

New chat, Images on, Aspect ratio 4:3. Attach, in this order: `hero-group.jpg` from `assets-in\lifestyle`, then `glutathione.jpg` from `assets-in\products`.

```
Edit the first attached photo. Keep the five vials exactly as they are: the same glass, the same deep matte pine green caps with silver crimps, and the same printed labels, word for word, with the same logo and the same colored lines. Do not change, add or remove any word on any label, and add no other text anywhere. Keep the same pale white marble tabletop with soft gray veining, the same white marble risers, the same soft pale mint wall fading to white, the same bright cool daylight from the upper left and the same horizontal 4 by 3 framing.

Add one more vial, so there are exactly six. The new vial is the Glutathione vial from the second attached photo: same glass, same pine green cap and silver crimp, and the same printed label, word for word, with the word Glutathione, the three small lines and Rx ONLY. Take only the vial from the second photo. Do not bring any water, splash or droplets into the scene.

Arrange the six vials in one row across the frame, side by side, evenly spaced, none in front of or behind another, none touching. From left to right: Microdosing GLP-1, Semaglutide, Tirzepatide, NAD+, Glutathione, Sermorelin. The two outer vials stand on the marble tabletop. The two vials next to them stand on low marble risers. The two center vials stand on taller marble risers of equal height. Make all six vials the same size, slightly smaller than in the first photo so the row fits with clean space on both sides. Every label faces the camera, fully visible, sharp, dry and readable.

No water, no plants, no other objects, no syringe, no needle.
```

### 5. Wide Sermorelin for the Hormone support tile

Why: the home page Hormone support tile still borrows the water photo.

Go back to the Sermorelin marble chat from Nov 16 and press retry under the last message. If that chat is gone: new chat, Aspect ratio 4:3, attach `sermorelin-marble.jpg` from `assets-in\products`, and paste:

```
Make a horizontal 4 by 3 version of this exact image. Keep the vial, the label, the marble riser, the light and the background exactly the same, word for word on the label. Only widen the frame, showing more of the marble tabletop and the mint wall on both sides, with the vial centered and generous empty space around it. Add nothing new to the scene.
```

### 6. NAD+ vial on marble

Why: the NAD+ nasal spray and dropper are on marble and the NAD+ vial is still in water, so the three do not match.

New chat, Images on, Aspect ratio 3:4, attach `nad.jpg` from `assets-in\products`.

```
Edit the attached photo. Keep the vial exactly the same: the same clear glass vial, the same deep matte pine green cap, the same silver crimp, and the same printed label, word for word, with the same logo, the same violet line and the same layout. Do not change, add or remove any word on the label, and add no other text anywhere. Keep the same camera height and the same vertical 3 by 4 framing, with the vial centered and slightly smaller in the frame so there is clear space above the cap.

Change only the setting. Remove all the water: no splash, no droplets, no wet surface, no reflection. Place the vial upright on one simple solid white marble riser with crisp edges, standing on a pale white marble tabletop with soft gray veining. Background a soft pale mint wall, color EEF5F1, fading to white at the top. Bright cool daylight from the upper left, a soft natural shadow to the lower right of the vial, crisp studio product photography. The vial and label stay dry, sharp and fully readable.

Show exactly one vial. No other objects, no plants, no second vial, no bottle, no box, no hands, no syringe, no needle.
```

## Vale's side, no Gemini needed

- When the opening clip arrives: cut it in, and add the four step names on screen as she says "four steps".
- When clip 5 arrives: it drops into the Messenger section on the next build.
- When the clinician photo arrives: convert it and use it on the site steps.
- When the clinician motion clip arrives: use it under the closing line in the video in place of the still photo.
- When the group shot arrives: convert it, use it on the home page hero and in the video's closing scene in place of the six tiles.
- Done Nov 17: the NAD+ nasal spray and dropper photos are on the NAD+ page as the Forms card.
- Dourado, Nov 17: a proper photo of the oral GLP-1 before that offering goes on the site. Two shots on the marble set, edited from the Tirzepatide photo so the label matches: Semaglutide oral, a white HDPE bottle with the pine cap per BRAND.md section 6 and the label reading Semaglutide, and the Microdosing GLP-1 oral form, an amber glass dropper. Save as `semaglutide-oral.jpg` and `microdosing-oral.jpg` in `assets-in/products/`, then `python -I tools/prepare_images.py`.
- Next photo for the needle-free section on the home page: the Microdosing GLP-1 oral form, amber glass dropper per BRAND.md section 6, same marble set, edited from the Tirzepatide photo method. Until it exists the home tile shows the microdosing vial.
- Add a Find your program button under the video player on the Learn page.
- Send the finished video and every new image through vc-reviewer. The reviewer has not yet seen the new closing line, "and it's made after a review of your health history", or the closing scene.
- Update `docs/gemini-prompts.md` with the prompts that passed.
- Logo, asked by Dourado Nov 16: he wants it crisp and in the site's colors, because the purple and violet gradient clashes with the pine, jade and mint. The designer's vector already exists at `brand/logo/VelaCore Health_01/VelaCore Health-01.svg`; the site is using a small PNG of it. Plan: keep the designer's shape, since it is printed on every vial label in every product photo, and prepare two or three color treatments in pine and jade as SVG for Dourado to choose from. Then update `docs/BRAND.md`, which today says the mark is never recolored, and swap the site files. A full redraw of the mark would mean remaking every product photo, so that is only on his explicit word.

## Waiting on a decision or on OpenLoop

- Whether the other four vial photos move from water to marble. Dourado to decide after seeing them side by side.
- Oral Semaglutide and oral Microdosing photos. The proposal gives a daily dose and not the form. Ask OpenLoop whether it is a tablet, drops or something else before making a picture.
- "Free evaluation" wording for a call to action. Not used until OpenLoop confirms in writing what the patient is charged.

## Asked by Dourado late on Nov 16, not started

- Product pictures and site sections by form. The injectable vials stay the lead for the site and for ads. He also wants the non-needle forms shown for people who are tired of injections: sprays, and oral forms. Within the six approved programs that means the NAD+ nasal spray and dropper, which are made, and the oral forms of Semaglutide and Microdosing GLP-1, which wait on OpenLoop naming the form. A form-based section on the site is a design and copy job for Vale, vc-copy and vc-reviewer.
- A men's sexual health category. He wants to add it and sees it as a strong seller. It is outside the six approved programs, so nothing is written or built for it. It needs, in order: Dourado's decision to change the approved list in CLAUDE.md and COMPLIANCE.md, a separate order form and fee from OpenLoop, a check of what LegitScript and the Meta and Google ad policies allow for that category, and then copy and images. Vale advised deciding it after the first six are certified.

## vc-reviewer, Nov 16

First pass blocked three things and all three were fixed the same night: the AI clinician's face on the step 2 photo and in the video's closing line clip, both now cropped to hands and chart, and a malformed 503A on the Microdosing vial in the hero, now patched. The second look passed all three for the site. Use of the video in any ad stays blocked. Two hand patches exist on `assets-in/lifestyle/hero-group.jpg`, both made with ffmpeg by copying a correct word from a neighboring vial in the same image, and both were compared pixel by pixel by the reviewer: HEALTH on the Semaglutide vial, copied from Tirzepatide, and 503A on the Microdosing GLP-1 vial, copied from Sermorelin. The version before the second patch is `_hero-group-six-before-503-patch.jpg`. The reviewer also set what the Learn page must carry beside the player; that list is in its Nov 16 report and must be built before the video goes on the page.

## Done on Nov 16

- Clip 3, redone once for a straight chain. Clip 4, first run.
- NAD+ nasal spray and NAD+ oral dropper, each in water and on marble.
- Sermorelin vial on marble, tall version.
- Narration re-recorded in Bella's voice and approved line by line. Details in `docs/video-peptides-script.md`.
- New mix: matched line levels, ambient bed, subtitles as words only, closing scene with the six programs and a button click with an ordinary mouse click sound. No lead-in sound effect; Dourado disliked both the chime and the swell.

## Clinician shot in the explainer, late Nov 16, waiting on Dourado

- The closing scene logo is now the site header lockup, jade mark with the pine and jade wordmark. vc-reviewer passed it.
- Dourado found the chin-down crop too tight: the eye goes to the chart, and the handwriting is scribble.
- Dourado's decision, Nov 16: the whole frame with her face, and no label over the shot. He tried the label and did not like how it looked.
- The disclosure moved to the closing scene small print: People and images are AI-generated illustrations, not real clinicians or patients. The same line must be visible text beside the player on the Learn page.
- The house rule in `docs/gemini-prompts.md` section 8 was rewritten to match. It is our own rule, not a quoted LegitScript rule. vc-reviewer has not seen this version yet; it goes back with the Learn page block.
- Fallback if LegitScript or the attorney objects: a new Veo clip, seen from behind her shoulder, reading a chart on a tablet, no writing and no face.
- Question for the attorney packet: is a labeled AI-generated clinician acceptable on a telehealth site under FTC rules and for LegitScript.

## Single vials on marble, Nov 16 late night

Dourado's decision: all six product photos on marble, no water.

- Made and checked line by line: `tirzepatide-marble.jpg`, `semaglutide-marble.jpg`, `microdosing-marble.jpg`, `glutathione-marble.jpg`, all in `assets-in/products`.
- The method that works: make one good photo, then attach it first and ask Gemini to change only the product name and the two colored lines. Same camera, riser and light every time, and the fine print stays as it was. Rebuilding the scene per vial gave a different camera and a broken 5 in 503A on the first Semaglutide try.
- Ask for the vial large in the frame, about three quarters of the height. Small vials are what made labels look blurry on the site.
- NAD+ and Sermorelin on the site are the earlier marble photos, cropped to match. Their riser and vial shape differ a little. Gemini hit its limit; redo both with the method above after the Nov 17 reset, attaching `tirzepatide-marble.jpg` first and `semaglutide-marble.jpg` second for the violet.
- The site copies in `public/images/products` were made directly with ffmpeg at 1200 by 1600, not with `tools/prepare_images.py`. The water versions are in git history.

## Step 4 photo for How it works, asked Nov 17 2026

Why: step 4 is ongoing reviews and support. The kitchen photo from the hero does not say that. Save the download as `step-support.jpg` in `assets-in/lifestyle`. Replaces `hero.webp` in the step 4 entry of the `flow` block in `tools/pages.py`.

New chat, Images on, Aspect ratio 4:3.

```
Photoreal candid photograph, horizontal 4 by 3, like a real moment someone caught on a phone, not a stock or studio image. A man about 45, ordinary build, short dark hair with a little gray, relaxed on a light linen sofa in a bright living room at home, morning daylight from a window on the left. He holds his phone in one hand and is typing a short message with his thumb, calm and unhurried, a small easy smile, looking at the phone. A mug of coffee on the side table, a plant in the corner, white walls, one pale mint cushion. The phone screen faces away from the camera and shows nothing readable. Cool natural daylight, soft shadows, true skin tones, shallow depth of field. No logos, no text anywhere, no watch, no medical items, no pills, no needles, no scale.
```

Reject if: any readable screen, any text, a logo, a medical item, a gym or workout look, a visibly thin or muscular build, or a face that reads as a known person.

## Three product images, Nov 18 2026 late, sent to Dourado's tablet

All three edit the same photo, `assets-in/products/semaglutide-oral.jpg`, so they match the set. New chat each time, Images on, aspect ratio 3:4. Vale files each download by its name and runs prepare_images. Sexual Health and Women's HRT stay off the site until those programs launch.

### I. Semaglutide oral, the lying bottle cut off at the right edge, save as `semaglutide-oral`

Attach `semaglutide-oral.jpg`.

```
Edit the attached photo. Keep everything exactly as it is: the standing bottle and its label, the white marble riser, the marble tabletop, the soft mint wall, the daylight from the upper left, the soft shadows and the vertical 3 by 4 framing.

Change only one thing. The bottle lying on its side, its loose cap and the spilled tablets are cut off at the right edge. Move all three a little to the left and slightly toward the camera, so the whole bottle, its whole label and the whole cap sit fully inside the frame, with a clear strip of marble and mint wall between them and the right edge.

The label on the lying bottle stays word for word as it is now. Add no other text anywhere. No other objects, no hands, no syringe, no needle.
```

### J. Sexual Health, save as `sexual-health`

Attach `semaglutide-oral.jpg` first, then `label-sexual-health.png`.

```
Edit the first attached photo. Keep the scene the same: the white marble riser, the pale marble tabletop with soft gray veining, the soft mint wall fading to white, the daylight from the upper left, the soft shadows, the camera height and the vertical 3 by 4 framing.

Remove the bottle lying on its side, its loose cap and every loose tablet, and fill that area with the same clean marble tabletop. Move the riser and the standing bottle to the center of the frame. The standing bottle stays the same: semi-translucent mint green, closed, with its deep pine green cap.

Replace the label on the standing bottle with the second attached label artwork, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin blue line, the words Sexual Health, the short blue dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the bottle, sharp and fully readable.

Exactly one bottle, closed. No loose tablets, no other objects, no hands, no syringe, no needle, and no other text anywhere.
```

### K. Women's HRT, save as `womens-hrt`

Attach `semaglutide-oral.jpg` first, then `label-womens-hrt.png`.

```
Edit the first attached photo. Keep the scene the same: the white marble riser, the pale marble tabletop with soft gray veining, the soft mint wall fading to white, the daylight from the upper left, the soft shadows, the camera height and the vertical 3 by 4 framing.

Remove the bottle lying on its side, its loose cap and every loose tablet, and fill that area with the same clean marble tabletop. Move the riser and the standing bottle to the center of the frame. The standing bottle stays the same: semi-translucent mint green, closed, with its deep pine green cap.

Replace the label on the standing bottle with the second attached label artwork, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin plum line, the words Women's HRT, the short plum dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the bottle, sharp and fully readable.

Exactly one bottle, closed. No loose tablets, no other objects, no hands, no syringe, no needle, and no other text anywhere.
```

Reject any result where a word on the label is misspelled, a line is added, or the bottle is cut off at an edge.

### Results, Nov 18 2026 late, sent by Dourado from his tablet

- J, Sexual Health: passed on the first try. The label matches the artwork word for word, with the blue line and dash. Filed as `assets-in/products/sexual-health.jpg`, 1792 by 2400. Not converted into public/ until the program launches.
- K, Women's HRT: rejected. Gemini kept the old Semaglutide small print, PRESCRIPTION COMPOUNDED and a misspelled S03A COMPOUNDING PHARMACY, and the violet line instead of plum. Retry K2 edits the passed Sexual Health image instead.
- I, Semaglutide oral: rejected. The lying bottle is still cut off at the right edge. Retry I2 asks for a zoom out.

### K2. Women's HRT retry

Attach the passed Sexual Health image first, then `label-womens-hrt.png`.

```
Edit the first attached photo. Keep everything exactly the same: the bottle, the cap, the riser, the marble, the mint wall, the light, the shadows and the framing.

Change only two things on the label. Replace the words Sexual Health with the words Women's HRT, in the same serif font, size, color and position, matching the second attached label artwork. Change the thin blue line under the dark green panel and the short blue dash under the name to plum, the same plum as in the second attached label.

Every other part of the label stays exactly as it is: the dark green panel with the white Velacore Health logo, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Add no other words or lines.
```

### I2. Semaglutide oral retry

Attach the original `semaglutide-oral.jpg`.

```
Edit the attached photo by zooming the camera out by about 20 percent, keeping the vertical 3 by 4 frame. Everything in the scene stays exactly the same and in the same place relative to everything else: the standing bottle on the white marble riser, the bottle lying on its side, its loose cap and the spilled tablets, the marble tabletop, the soft mint wall, the light and the shadows.

After zooming out, the whole bottle lying on its side, its whole label and the whole cap must sit fully inside the frame, with a clear strip of marble between them and the right edge. Extend the marble tabletop and the mint wall naturally to fill the new space.

Every label stays word for word as it is now. Add no other text anywhere. No other objects, no hands, no syringe, no needle.
```

### Results of the retries, Nov 18 2026 late

- K2, Women's HRT: passed. Label matches the artwork, plum line and dash. Filed as `assets-in/products/womens-hrt.jpg`, 1792 by 2400. Not converted into public/ until the program launches.
- I2, Semaglutide oral: rejected again. Gemini did not zoom out, the lying bottle is still cut off, and it misspelled 503A as S03A. Two edit attempts have failed to move the lying bottle. Vale's recommendation, I3: one standing bottle, made by swapping the label on the passed Sexual Health image, so it matches the two new bottles.

### I3. Semaglutide oral, one standing bottle

Attach the passed Sexual Health image first, then `label-semaglutide.png`.

```
Edit the first attached photo. Keep everything exactly the same: the bottle, the cap, the riser, the marble, the mint wall, the light, the shadows and the framing.

Replace the label on the bottle with the second attached label artwork, exactly as designed: the dark green panel with the white Velacore Health logo, the thin violet line, the word Semaglutide, the short violet dash, then three lines in small capitals, FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, 503A COMPOUNDING PHARMACY, and Rx ONLY in its outlined pill. 503A begins with the number five. Do not add, remove or change any word. The label stays sharp and fully readable.
```

## Five product images for the Nov 25 2026 programs, hidden until launch

Dourado approved B12 MIC, L-Carnitine and Lipo-C, and hair for men and for women on Nov 25 2026. Each picture edits a finished studio photo, so the set matches: same seamless warm white surface, mint to white background, daylight from the upper left, one soft shadow to the lower right, product about three quarters of the frame height. New chat each time, Images on, aspect ratio 3:4. Save each download in `assets-in/products/studio/` with `_hold-` in front of its name, so the converter skips it until launch. Check every label word for word against its artwork before keeping it.

### L. B12 MIC, save as `_hold-b12`

Attach `assets-in/products/studio/glutathione.jpg` first, then `brand/label/label-b12.png`.

```
Edit the first attached photo. Keep everything exactly as it is: the clear glass vial, its deep matte pine cap and silver crimp, the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing. The vial stays large, about three quarters of the frame height.

Change only the label. Replace it with the second attached label artwork, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin violet line, the words B12 MIC, the short violet dash, the two lines FOR PRESCRIPTION USE ONLY and PRESCRIPTION COMPOUNDED, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the curved glass edge to edge, sharp and fully readable.

Exactly one vial. No other objects, no hands, no syringe, no needle, no water, no sparkles, and no other text anywhere.
```

### M. L-Carnitine, save as `_hold-l-carnitine`

Same as L, with `brand/label/label-l-carnitine.png` second, and the words L-Carnitine in place of B12 MIC in the prompt.

### N. Lipo-C, save as `_hold-lipo-c`, PAUSED Nov 25 2026

Paused: vc-reviewer ruled the name Lipo-C may not appear on any public surface until OpenLoop gives its ingredients in writing and the attorney decides on the name. Do not make this picture yet.


Same as L, with `brand/label/label-lipo-c.png` second, and the words Lipo-C in place of B12 MIC in the prompt.

### O. Hair for Men, save as `_hold-hair-men`

Attach `assets-in/products/studio/nad-oral.jpg` first, the amber dropper bottle, then `brand/label/label-hair-men.png`.

```
Edit the first attached photo. Keep everything exactly as it is: the amber glass dropper bottle and its dropper cap, the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing. The bottle stays large, about three quarters of the frame height.

Change only the label. Replace it with the second attached label artwork, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Hair for Men, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the bottle, sharp and fully readable.

Exactly one bottle, closed. No hair, no people, no comb, no other objects, no hands, no syringe, no needle, no sparkles, and no other text anywhere.
```

### P. Hair for Women, save as `_hold-hair-women`

Same as O, with `brand/label/label-hair-women.png` second, and the words Hair for Women in place of Hair for Men in the prompt.

Reject if: any word on the label differs from its artwork, a second product appears, 503A appears anywhere, the product is smaller than about three quarters of the frame, or anything shows hair, a person or a before and after.

## Two pill jar pictures for the hair programs, Dec 1 2026

Dourado asked whether hair is only a dropper. It is not: both hair programs have topical options, a foam spray, and options taken by mouth. The dropper picture shows one form only, so each hair program gets a pill jar picture too, and the two are set side by side by the site tools, the way the Semaglutide page shows its two forms. One product per picture, as with every studio shot. New chat each time, Images on, aspect ratio 3:4. Save in `assets-in/products/studio/` as `hair-men-oral.jpg` and `hair-women-oral.jpg`. Check every label word against its artwork before keeping it.

### Q. Hair for Men, pill jar, save as `hair-men-oral`

Attach `assets-in/products/studio/semaglutide-oral.jpg` first, then `brand/label/label-hair-men.png`.

```
Edit the first attached photo. Keep everything exactly as it is: the frosted green pill jar with the tablets inside, its deep matte pine cap, the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing. The jar stays the same size and stands level.

Change only the label. Replace it with the second attached label artwork, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Hair for Men, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the jar, sharp and fully readable.

Exactly one jar, closed. No hair, no people, no comb, no loose tablets, no other objects, no hands, no syringe, no needle, no sparkles, and no other text anywhere.
```

### R. Hair for Women, pill jar, save as `hair-women-oral`

Same as Q, with `brand/label/label-hair-women.png` second, and the words Hair for Women in place of Hair for Men in the prompt.

Reject if: any word on the label differs from its artwork, the words PRESCRIPTION COMPOUNDED or 503A appear, a second product appears, the jar tilts, or anything shows hair, a person or a before and after.

## Foam spray pictures for the hair programs, Dec 1 2026

Dourado saw the foam spray in the hair price list and asked for a picture of it. Both hair programs list a minoxidil 5% foam spray. One product per picture. New chat each time, Images on, aspect ratio 3:4. Save in `assets-in/products/studio/` as `hair-men-foam.jpg` and `hair-women-foam.jpg`. Check every label word against its artwork before keeping it.

### S. Hair for Men, foam spray, save as `hair-men-foam`

Attach `assets-in/products/studio/hair-men.jpg` first, the dropper bottle, then `brand/label/label-hair-men.png`.

```
Edit the first attached photo. Keep the scene exactly as it is: the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing.

Replace the dropper bottle with one foam pump bottle: a tall, slim, straight-sided cylinder bottle in matte white, with a deep matte pine green foaming pump top and a clear protective cap over the pump. It stands upright and level, centered where the dropper bottle stood, about three quarters of the frame height.

Put the second attached label artwork on the front of the bottle, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Hair for Men, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the bottle, sharp and fully readable.

Exactly one bottle, closed. No foam, no hair, no people, no comb, no other objects, no hands, no syringe, no needle, no sparkles, and no other text anywhere.
```

### T. Hair for Women, foam spray, save as `hair-women-foam`

Same as S, with `assets-in/products/studio/hair-women.jpg` first and `brand/label/label-hair-women.png` second, and the words Hair for Women in place of Hair for Men in the prompt.

Reject if: any word on the label differs from its artwork, foam or a second product appears, the bottle tilts, the words PRESCRIPTION COMPOUNDED or 503A appear, or anything shows hair, a person or a before and after.

## Form pictures for Sexual Health and Women's HRT, Dec 1 2026

Dourado saw that the Sexual Health picture was an injection style vial. OpenLoop's papers name three forms for Sexual Health, single-dose vials, dissolving tablets in a pouch, and a daily 28 pack, and never say the vial is injected. The vial picture is off the site. These prompts picture the forms we can show safely. The single-dose vial is not pictured until OpenLoop says what it looks like and how it is taken. Women's HRT already has its pill jar; it gains a patch, a gel and a cream so the forms can be shown together, the way the hair pictures are.

The packaging in each prompt is our illustration of the form, not OpenLoop's real packaging, which we have not seen. The site already says product images are illustrations.

One product per picture. New chat each time, Images on, aspect ratio 3:4. Save each in `assets-in/products/studio/` under the name in its heading.

### U. Sexual Health, dissolving tablets, save as `sexual-health-tablets`

Attach `assets-in/products/studio/womens-hrt.jpg` first, the pill jar scene, then `brand/label/label-sexual-health.png`.

```
Edit the first attached photo. Keep the scene exactly as it is: the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing.

Replace the pill jar with one stand-up pouch: a flat bottomed, resealable matte white pouch with a pressed zip seal across the top and softly rounded corners, the kind that holds small sealed packets. It stands upright and level on its own base, centered where the jar stood, about two thirds of the frame height.

Put the second attached label artwork on the front of the pouch, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Sexual Health, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label sits flat on the front of the pouch, sharp and fully readable.

Exactly one pouch, sealed. No tablets, no packets outside the pouch, no people, no hands, no vial, no syringe, no needle, no sparkles, and no other text anywhere.
```

### V. Sexual Health, daily pack, save as `sexual-health-daily`

Attach `assets-in/products/studio/womens-hrt.jpg` first, then `brand/label/label-sexual-health.png`.

```
Edit the first attached photo. Keep everything exactly as it is: the scene, the light, the shadow, the framing, and the pill jar itself with its shape, its size, its lid and the tablets inside.

Change only the label on the jar. Replace it with the second attached label artwork, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Sexual Health, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the jar, sharp and fully readable.

Exactly one jar, closed. No loose tablets, no people, no hands, no vial, no syringe, no needle, no sparkles, and no other text anywhere.
```

### W. Women's HRT, patch, save as `womens-hrt-patch`

Attach `assets-in/products/studio/womens-hrt.jpg` first, then `brand/label/label-womens-hrt.png`.

```
Edit the first attached photo. Keep the scene exactly as it is: the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing.

Replace the pill jar with one small flat carton, the size of a carton that holds skin patches: a slim upright rectangular box in matte white with a deep matte pine green band across its top edge. It stands upright and level, centered where the jar stood, about two thirds of the frame height, turned very slightly so one narrow side shows.

Put the second attached label artwork on the front of the carton, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Women's HRT, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label sits flat on the front, sharp and fully readable.

In front of the carton, lying flat on the surface, one small square translucent patch with rounded corners on its clear backing sheet, plain, with no print on it.

Exactly one carton and one patch. No skin, no people, no hands, no vial, no syringe, no needle, no sparkles, and no other text anywhere.
```

### X. Women's HRT, gel, save as `womens-hrt-gel`

Attach `assets-in/products/studio/womens-hrt.jpg` first, then `brand/label/label-womens-hrt.png`.

```
Edit the first attached photo. Keep the scene exactly as it is: the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing.

Replace the pill jar with one pump bottle: a short, straight-sided cylinder bottle in matte white with a deep matte pine green metered pump top and a clear protective cap over the pump. It stands upright and level, centered where the jar stood, about two thirds of the frame height.

Put the second attached label artwork on the front of the bottle, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Women's HRT, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the bottle, sharp and fully readable.

Exactly one bottle, closed. No gel, no skin, no people, no hands, no vial, no syringe, no needle, no sparkles, and no other text anywhere.
```

### Y. Women's HRT, cream, save as `womens-hrt-cream`

Attach `assets-in/products/studio/womens-hrt.jpg` first, then `brand/label/label-womens-hrt.png`.

```
Edit the first attached photo. Keep the scene exactly as it is: the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing.

Replace the pill jar with one cream tube: a matte white squeeze tube standing upright on its flat, deep matte pine green screw cap, with the crimped end at the top. It stands level, centered where the jar stood, about two thirds of the frame height.

Put the second attached label artwork on the front of the tube, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin green line, the words Women's HRT, the short green dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label reads upright, top to bottom, sharp and fully readable.

Exactly one tube, closed. No cream, no applicator, no skin, no people, no hands, no vial, no syringe, no needle, no sparkles, and no other text anywhere.
```

Reject any of U to Y if: any word on the label differs from its artwork, a second product appears beyond what the prompt names, the product tilts, the words PRESCRIPTION COMPOUNDED or 503A appear, a vial, syringe or needle appears, or anything shows a person, skin or a before and after.

## Sexual Health single-dose vial, Dec 2 2026

Dourado found another Agile partner's page that pictures the Sexual Health single-dose vial as a small clear plastic twist-off vial of liquid, not a glass injection vial. What the patient receives and how it is taken is NOT confirmed by OpenLoop in writing. So this picture is made for the local preview only. It does not go on the live site until Jordan confirms what the vial is. Nothing from that partner's page is copied: not its name, its colours, its label or its words. Only the plain shape of the container is used.

One product per picture. New chat, Images on, aspect ratio 3:4. Save in `assets-in/products/studio/` as `sexual-health-vial`.

### Z. Sexual Health, single-dose vial, save as `sexual-health-vial`

Attach `assets-in/products/studio/womens-hrt.jpg` first, the pill jar scene, then `brand/label/label-sexual-health.png`.

```
Edit the first attached photo. Keep the scene exactly as it is: the seamless warm white surface curving up into the soft mint to white background, the daylight from the upper left, the one soft shadow to the lower right, the camera height and the vertical 3 by 4 framing.

Replace the pill jar with one small single-dose plastic vial: a slim, clear, soft translucent plastic container, the kind with a flat paddle shaped tab on top that twists off. The body is filled with a clear, colourless liquid. It stands upright and level, centered where the jar stood, about two thirds of the frame height. The tab is clear plastic, flat and plain, with no print on it. Nothing about it looks like glass, a rubber stopper, a metal cap or a syringe.

Put the second attached label artwork on the front of the vial's lower body, exactly as designed: the dark green top panel with the white Velacore Health logo, the thin line, the words Sexual Health, the short dash, FOR PRESCRIPTION USE ONLY, and Rx ONLY in its outlined pill. Do not add, remove or change any word. The label wraps the front of the body, sharp and fully readable, and the clear liquid shows above it.

Exactly one vial, sealed. No second vial, no people, no hands, no syringe, no needle, no tablets, no sparkles, and no other text anywhere. No orange, no red, no flame or arrow marks.
```

Reject it if: any word on the label differs from its artwork, the container looks like a glass injection vial or has a metal cap or rubber stopper, the liquid is coloured, a second product appears, the vial tilts, or any text other than the label appears, including any letters on the tab or body.

### AA. Sexual Health, group photo of the three forms, save as `_group-sexual-health`

The vial picture, `sexual-health-vial`, passed its label check Dec 2 2026 and is backed up to the Drive. This one replaces the stitched pouch and jar pair with one photo of all three forms. Local preview only until the single-dose vial is confirmed. New chat, Images on, aspect ratio 3:4. Attach, in this order: `assets-in/products/studio/_group-womens-hrt.jpg` for the arrangement, then `sexual-health-tablets.jpg`, `sexual-health-daily.jpg` and `sexual-health-vial.jpg`.

```
Make one new photo in the same seamless warm white surface and soft mint to white background as the attached pictures, with the daylight from the upper left, one soft shadow to the lower right, and a vertical 3 by 4 frame. Arrange the three products from the last three attached pictures together, close, staggered and not in a straight line, the way the first attached picture arranges its products: the white stand-up pouch, the pill jar, and the clear plastic single-dose vial with its wide flat tab. Keep each product exactly as it appears in its own picture, with its own shape, size, colour and label. Every label is fully visible and sharp, with every word exactly as in its own picture, and no label is hidden behind another product. The products take about 90 percent of the picture's width. The shadows agree with each other.

Exactly three products. No tablets, no loose packets, no people, no hands, no syringe, no needle, no sparkles, no flame or arrow marks, and no text anywhere except the three labels.
```

Reject it if: any label word differs from its own picture, a product is hidden, cut off or changed in shape, a fourth product appears, the vial gets a metal cap or a stopper, or the words PRESCRIPTION COMPOUNDED or 503A appear.
