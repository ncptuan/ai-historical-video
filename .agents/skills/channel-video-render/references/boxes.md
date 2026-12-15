# Placing ink on a picture

`box` is `[x0, y0, x1, y1]` as fractions of the image (0,0 top-left), around the words the mark picks (`target` in the plan). A circle goes around the box; an underline runs along its bottom edge. A target that wraps over two lines takes two boxes, in reading order.

How to get fractions that hold:
- Open the image. Text pages and strips: find the line, then count characters. A line is set at nearly one width per character, so the x of a phrase is the line's left edge plus its character index times (line width ÷ characters in the line). Reading a position straight off the picture was off by up to a third of the image in the first render.
- Height: take the line's centre and give the box about one line either side; boxes on neighbouring lines then do not overlap.
- Photos: a small box around the named object (a sign, a logo), a little larger than the object.
- Render stills at a time after the mark has finished drawing (start + 1 s) and look at the circle against the words; shift a box by a few hundredths until the right words sit inside.
- Words a picture only shows partly (a hyphenated word, a line cut by the crop) go in the box as far as they are visible.

Text that is small on a phone is a limit of the source image, not of the box. The page zooms to the box (at most 2.3×); wide targets zoom less. Report such images rather than enlarging a crop.
