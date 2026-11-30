# Gemini label redo, Nov 30 2026

Done without Gemini, Nov 30 2026, on Dourado's ask. Vale removed the line by script from all 17 photos, then rebuilt every copy made from them: the product sizes, tiles, squares, thumbnails, the square home picture, the share picture, the Learn cards, the gym ads and the Learn video end card. vc-reviewer PASS after three rounds. The old versions are kept as _prev-<name>-503a.jpg beside each source, and the old video as 03-edits/peptides-video/peptides-explained-503a-backup.mp4. The new sources are backed up in the business Drive with names ending -no503a-nov30. The prompts below stay only as a fallback.

Why: OpenLoop would not confirm 503A in writing, and Dourado said on Nov 30 2026 to remove it. The site text is fixed. Every product photo still prints a third line on the label, 503A COMPOUNDING PHARMACY. These prompts take that one line off and keep everything else the same. vc-reviewer says the photos must be replaced before the LegitScript application and before any vial picture runs in an ad or at Crunch.

The new label reads, top to bottom: the Velacore Health logo on the dark green panel, the thin colored line, the program name, the short colored dash, FOR PRESCRIPTION USE ONLY, PRESCRIPTION COMPOUNDED, then Rx ONLY in its outlined pill. The artwork for each program is in `brand/label/`, already updated.

## How to run each one

1. Open a new Gemini chat, Images on.
2. Attach the photo named in the list below. Nothing else on the first try.
3. Paste the prompt below. The same prompt works for every photo.
4. Save the download to your Downloads folder and tell Vale the number. Vale checks every label word by word, enlarged, then files it and rebuilds the site.

One photo at a time. Start with 1, Tirzepatide, since it shows on the most pages.

## The prompt

```
Edit the attached photo. Change one thing only.

On every label, delete the last line of small capital text, the line that reads 503A COMPOUNDING PHARMACY. After the edit, each label reads, under the product name and the short colored dash: FOR PRESCRIPTION USE ONLY, then PRESCRIPTION COMPOUNDED, then Rx ONLY in its outlined pill. Move the Rx ONLY pill up slightly so the spacing looks even. Fill the freed space with the same plain white label paper.

Keep everything else exactly as it is: every bottle, vial and cap, the logo, the product names, the colored lines and dashes, the fonts, the surface, the background, the light, the shadows, the camera angle, the framing and the size of every product. Do not retype, respell or restyle any other word. Add nothing.
```

## If Gemini changes other words

Try once more in a new chat. Attach the photo first, then the program's label artwork from `brand/label/`, for example `label-tirzepatide.png`, and use this prompt. It works for photos with one product only; for the group photos, use the main prompt again.

```
Edit the first attached photo. Keep everything exactly as it is: the product, its cap, the surface, the background, the light, the shadows, the camera angle and the framing.

Change only the label. Replace it with the second attached label artwork, exactly as designed, word for word, in the same layout and fonts. Do not add, remove or change any word. The label stays sharp and fully readable. Add nothing else anywhere.
```

## The photos, in order

Single products. Attach from `assets-in/products/studio/`.

1. `tirzepatide.jpg`
2. `semaglutide.jpg`
3. `semaglutide-oral.jpg`
4. `microdosing.jpg`
5. `microdosing-oral.jpg`
6. `nad.jpg`
7. `nad-nasal.jpg`
8. `nad-oral.jpg`
9. `glutathione.jpg`
10. `sermorelin.jpg`

Group photos. Each label is small here, so check that the line is gone from every one.

11. `assets-in/lifestyle/hero-group.jpg`, the six vials. It is also the share picture.
12. `assets-in/lifestyle/goal-weight.jpg`, the three weight vials. It is also the gym ad photo.
13. `assets-in/lifestyle/goal-vitality.jpg`, NAD+ and Glutathione.
14. `assets-in/lifestyle/goal-hormone.jpg`, Sermorelin.
15. `assets-in/products/learn-sema-tirz.jpg`
16. `assets-in/products/learn-microdosing.jpg`
17. `assets-in/products/learn-forms.jpg`

Not needed: the two hidden photos, Sexual Health and Women's HRT, never had the line.

## Reject the download if

- any word on any label is changed, misspelled or blurred,
- 503A or any part of that line is still visible on any label,
- a product moved, changed shape, color or size, or a product was added or lost,
- the background, light or framing changed noticeably.

## What Vale does with each pass

Keeps the old file as `_prev-<name>-503a.jpg` next to it, saves the new one under the old name, runs `python -I tools/prepare_images.py <name>`, or `--goals` for the goal photos, rebuilds, runs `python -I tools/make_og.py` after 11 and `python -I tools/make_gym_ads.py` after 12, uploads the source to the business Drive folder, and ticks it off here. After all 17: both checks, vc-reviewer, then the push waits for Dourado's OK.

## Ticked off

All 17, by script, Nov 30 2026.
