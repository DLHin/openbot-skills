---
name: PDF size reduction
description: Reduce scanned PDFs or photos to a strict file-size limit while
  preserving page dimensions and image order. Use this skill when standard PDF
  utilities are unavailable and bundled Python PDF/image libraries are present.
---

1. Check the source files, requested maximum size, and available tools. Prefer standard PDF utilities if installed; otherwise locate the bundled Python runtime and inspect availability of `pypdf` and Pillow (`PIL`). Avoid unnecessary dependency installation when bundled libraries suffice.
2. For an existing scanned PDF, use `pypdf` to inspect pages and image resources, then reduce embedded image data with available image libraries while preserving each page’s dimensions and structure. Save to a new output file; adjust image quality or resolution only as needed to meet the limit.
3. For photos, use Pillow to open and compress/resize images as needed, then create a PDF with `pypdf` or Pillow. Put the front image before the back when the inputs represent front and back.
4. Check the output file size in bytes against the requested limit; leave headroom rather than aiming exactly at the threshold. Reopen the PDF and verify page count and dimensions, and render every page to confirm it displays correctly. For photo PDFs, verify page order.
5. Return the resulting file and state its size and verification results. Do not claim success unless the file is below the requested limit and every page has been checked.
