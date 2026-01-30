---
name: wechat-redpacket-cover
description: Complete workflow assistance for creating WeChat red packet covers, from ideation to upload. Use when users want to create WeChat red packet covers (微信红包封面), need help generating AI art prompts for festive/holiday covers, need to compress/resize images to WeChat specifications (957x1278, <500KB), need copyright documentation for platform submission, or want guidance on the full red packet cover creation process.
---

# WeChat Red Packet Cover Creator

Complete toolkit for creating WeChat red packet covers from concept to platform submission. This skill orchestrates four phases: creative prompt generation, image standardization, copyright preparation, and upload guidance.

## Prerequisites

Before starting, ensure Python dependencies are installed:

```bash
# Install required dependencies
pip install -r scripts/requirements.txt
```

The `requirements.txt` includes Pillow for image processing.

## Four-Phase Workflow

### Phase 1: Creative Generation (Prompt Master)

**When to use**: User wants to create a red packet cover or needs an AI art prompt.

**Objective**: Generate a NanoBanana-optimized prompt for Flowith.io.

**Steps**:

1. **Understand user intent**
   - Ask about theme (zodiac year, style preference, color scheme)
   - Clarify if there are specific elements they want included
   - Example questions: "What zodiac year or theme?", "What style (cyberpunk, traditional Chinese, minimalist)?"

2. **Generate prompt using the script**
   ```bash
   python scripts/prompt_master.py "赛博朋克风格的蛇年"
   ```

   Available styles: 赛博朋克 (cyberpunk), 中国风 (traditional Chinese), 简约 (minimalist), 国潮 (Chinese trendy), 水墨 (ink wash), 卡通 (cartoon), 3D, 剪纸 (paper cutting), 喜庆 (festive)

   Available zodiac keywords: 鼠牛虎兔龙蛇马羊猴鸡狗猪

3. **Present prompt to user**
   - Show the generated natural-language prompt
   - Explain that it's optimized for 3:4 vertical ratio with top 30% clear space
   - Optional: Save to file with `--save` flag if user wants to keep it

4. **Open Flowith.io**
   - Provide the prompt to user
   - Instruct to paste into NanoBanana on Flowith.io
   - Wait for user to generate and download their favorite image

**Design requirements emphasized**:
- Vertical composition (3:4 ratio)
- Top 30% spacious and clean for user information overlay
- Vibrant colors and festive atmosphere
- 8K resolution, ultra-detailed

### Phase 2: Image Standardization (Image Shrinker)

**When to use**: User has generated/downloaded an image that needs WeChat formatting.

**Objective**: Transform image to WeChat red packet cover specifications.

**Steps**:

1. **Confirm user has downloaded image**
   - Ask user to provide the image path
   - Verify the file exists using Read tool if needed

2. **Process image with the script**
   ```bash
   python scripts/image_shrinker.py path/to/image.png
   ```

   The script will:
   - Resize to 957x1278 pixels (WeChat standard)
   - Center-crop if aspect ratio doesn't match
   - Compress to under 500KB
   - Output as JPEG with quality 60-95 (auto-adjusted)
   - Name output as `{original}_wechat_cover.jpg`

3. **Verify output**
   - Check that output file was created
   - Confirm size is under 500KB
   - Report dimensions and compression ratio to user

4. **Optional adjustments**
   - If quality is insufficient, user can specify `--max-size` (e.g., 450KB)
   - If user wants custom output name, use `--output` flag

**Technical specifications**:
- Target size: 957 x 1278 pixels
- Max file size: 500KB (configurable)
- Format: JPEG
- Cropping: Center-crop maintains focal point

### Phase 3: Copyright Preparation (Copyright Lawyer)

**When to use**: User needs copyright documentation for WeChat platform submission.

**Objective**: Generate legally compliant copyright declaration.

**Steps**:

1. **Gather required information**
   - Work name (red packet cover name)
   - Creator name (user's name or studio name)
   - Creation date (defaults to today if not specified)
   - AI tool used (defaults to NanoBanana/Flowith)

2. **Generate copyright document**
   ```bash
   python scripts/copyright_lawyer.py --name "蛇年赛博朋克红包" --creator "张三"
   ```

   Three format options:
   - `simple` (default): Basic copyright declaration for personal use
   - `formal`: Detailed legal terms for commercial use, includes contact fields
   - `english`: English version for international scenarios

   Use `--format formal` for commercial submissions

3. **Save documentation**
   - Always save to file with `--save` flag
   - Optional: Use `--markdown` for Markdown format
   - Optional: Specify `--output` for custom filename

4. **Present to user**
   - Show the generated copyright text
   - Explain they may need to print and sign for formal submissions
   - Remind them this is supporting documentation, not legal advice

**Format selection guide**:
- Personal use: `simple`
- Commercial/platform submission: `formal`
- International audiences: `english`

### Phase 4: Submission & Upload Guidance

**When to use**: User is ready to submit to WeChat platform.

**Objective**: Guide through platform submission process.

**Steps**:

1. **Pre-submission checklist**
   - Confirm files ready:
     - [ ] Processed image (957x1278, <500KB, JPEG)
     - [ ] Copyright documentation (signed if formal)

2. **Platform requirements reminder**
   - WeChat Red Packet Cover Platform requires:
     - Enterprise certification OR individual creator certification
     - Copyright proof documentation
     - Image meeting specifications (already done in Phase 2)

3. **Design validation checklist**
   - [ ] Top 30% relatively clear (not obscuring user info)
   - [ ] No brand logos or trademarks
   - [ ] No celebrity portraits without authorization
   - [ ] Festive/appropriate theme
   - [ ] High quality, vibrant colors

4. **Upload guidance**
   - Direct user to WeChat Red Packet Cover submission portal
   - Remind to upload both image and copyright documentation
   - Note that review typically takes 1-3 business days

**Common rejection reasons to avoid**:
- Contains unauthorized brand logos
- Uses celebrity likeness
- Content violates platform policies
- Image quality insufficient
- Missing copyright documentation
- Top area blocks user information display

## Advanced Usage Tips

### Combining multiple styles
```bash
python scripts/prompt_master.py "赛博朋克+国潮风格的龙年"
```

### Specifying color tones
```bash
python scripts/prompt_master.py "红金色调的喜庆兔年"
```

### Custom aspect ratio
```bash
python scripts/prompt_master.py "简约马年" --ratio 9:16
```

### Batch processing images
```bash
for img in *.png; do
    python scripts/image_shrinker.py "$img"
done
```

### Specifying AI tool in copyright
```bash
python scripts/copyright_lawyer.py -n "作品名" -c "创作者" --tool "DALL-E 3"
```

## Troubleshooting

**Issue**: Generated image quality drops after compression
- Use higher resolution source (upscale in NanoBanana)
- Increase `--max-size` slightly (e.g., 480KB)
- Ensure source image is high quality

**Issue**: Prompt not generating desired style
- Try combining style keywords
- Add specific elements explicitly in theme
- Adjust prompt and regenerate in NanoBanana

**Issue**: Platform rejection
- Review checklist in Phase 4
- Ensure top 30% is clear/light background
- Verify no unauthorized content (brands, celebrities)
- Check copyright documentation is complete

## Technical Notes

- **Prompt script**: Outputs natural language prompts optimized for NanoBanana
- **Image script**: Uses Pillow for high-quality resizing and compression
- **Copyright script**: Generates text-based declarations (not legal advice)
- All scripts are Python 3.7+ compatible

## File Locations

- Scripts: `scripts/prompt_master.py`, `scripts/image_shrinker.py`, `scripts/copyright_lawyer.py`
- Dependencies: `scripts/requirements.txt`
- Output files: Generated in current working directory unless specified otherwise

## Legal Disclaimer

1. These tools assist creation but don't guarantee platform approval
2. Users must ensure content complies with laws and platform policies
3. AI-generated content copyright varies by jurisdiction - consult lawyer if needed
4. Tool creator not liable for legal issues arising from user's submissions
