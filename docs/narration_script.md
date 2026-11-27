# Narration Script (Timestamped)

AI Voice: `en-US-AndrewMultilingualNeural` · Generated automatically from `_Code/timing.json`.

## Scene 1: Hook / Context (40.00 s, starts at 0:00.00)

| Scene Time | Film Time | Slot (s) | Audio (s) | Narration |
|---|---|---|---|---|
| 0:00.00 | 0:00.00 | 7.25 | 5.59 | The gradient vector: how calculus finds the steepest path up any smooth surface. |
| 0:07.25 | 0:07.25 | 11.75 | 10.38 | Imagine standing in thick fog on the side of a smooth mountain, whose height above each map coordinate x, y is given by a function f of x, y. |
| 0:19.00 | 0:19.00 | 11.00 | 9.68 | You want to climb higher as fast as possible. You could step east, north, or in any direction around a full three-hundred-sixty-degree compass. |
| 0:30.00 | 0:30.00 | 10.00 | 8.70 | Instead of testing infinitely many directions one by one, multivariable calculus gives us a single vector that points straight uphill. |

## Scene 2: Concept Introduction (45.00 s, starts at 0:40.00)

| Scene Time | Film Time | Slot (s) | Audio (s) | Narration |
|---|---|---|---|---|
| 0:00.00 | 0:40.00 | 10.50 | 8.79 | Let us make this precise. A scalar function f of x, y takes a point x, y in the plane and outputs a single height z. |
| 0:10.50 | 0:50.50 | 11.25 | 9.99 | At a point x-naught, y-naught, slice the surface along constant y. The slope of that curve is the partial derivative of f with respect to x. |
| 0:21.75 | 1:01.75 | 8.25 | 6.99 | Now slice along constant x. The slope in the north direction is the partial derivative of f with respect to y. |
| 0:30.00 | 1:10.00 | 15.00 | 13.62 | Pack those two slopes into a two-dimensional vector, and you get the gradient of f. By the end of this video, you will see why this simple pair of slopes points in the direction of steepest increase. |

## Scene 3: Visual Intuition (64.25 s, starts at 1:25.00)

| Scene Time | Film Time | Slot (s) | Audio (s) | Narration |
|---|---|---|---|---|
| 0:00.00 | 1:25.00 | 13.00 | 11.43 | To see why, zoom closely into our point on the surface. Just as a smooth curve looks straight up close, a smooth surface flattens into its tangent plane. |
| 0:13.00 | 1:38.00 | 15.00 | 13.83 | Take a tiny step h along any unit direction u with components u-x and u-y. Because the tangent plane is flat, the height change equals partial x times h u-x, plus partial y times h u-y. |
| 0:28.00 | 1:53.00 | 9.75 | 8.56 | Divide by h, and we get the directional derivative: the slope in direction u is simply the dot product of the gradient vector with u. |
| 0:37.75 | 2:02.75 | 11.00 | 9.61 | Geometrically, that dot product equals the length of the gradient, times the length of u, which is one, times cosine of the angle theta between them. |
| 0:48.75 | 2:13.75 | 15.50 | 14.23 | Cosine theta hits its maximum value of one precisely when theta is zero, when u points along the gradient. At ninety degrees it drops to zero, and opposite it reaches minus one. |

## Scene 4: Worked Example (74.00 s, starts at 2:29.25)

| Scene Time | Film Time | Slot (s) | Audio (s) | Narration |
|---|---|---|---|---|
| 0:00.00 | 2:29.25 | 11.25 | 9.60 | Let us test this on a concrete surface: f of x, y equals x squared plus two y squared, evaluated at the point three, two. |
| 0:11.25 | 2:40.50 | 16.50 | 15.32 | First, compute both partial derivatives. Differentiating with respect to x gives two x, which at three, two equals six. Differentiating with respect to y gives four y, which equals eight. |
| 0:27.75 | 2:57.00 | 18.00 | 16.71 | So the gradient vector at three, two is six, eight. Its magnitude is the square root of six squared plus eight squared, which is ten. Dividing by ten gives the steepest unit direction: zero point six, zero point eight. |
| 0:45.75 | 3:15.00 | 15.75 | 14.54 | Check other unit directions with the dot product. Due east gives six. Zero point eight, zero point six gives nine point six. Only zero point six, zero point eight achieves the full slope of ten. |
| 1:01.50 | 3:30.75 | 12.50 | 11.22 | And along zero point eight, minus zero point six, which is perpendicular to the gradient, the dot product is four point eight minus four point eight, equals zero. |

## Scene 5: Interpretation (48.75 s, starts at 3:43.25)

| Scene Time | Film Time | Slot (s) | Audio (s) | Narration |
|---|---|---|---|---|
| 0:00.00 | 3:43.25 | 18.25 | 16.74 | Look at what that zero means on the contour map. Through three, two runs the ellipse x squared plus two y squared equals seventeen. Moving tangent to this level curve changes height by zero, so the gradient must stand perpendicular to it. |
| 0:18.25 | 4:01.50 | 15.00 | 13.67 | Drawing the gradient vector two x, four y across the entire plane reveals a field of arrows cutting every contour at ninety degrees, growing longest where contour lines pack closest together. |
| 0:33.25 | 4:16.50 | 15.50 | 14.11 | A tiny step of zero point one along the gradient raises f by about ten times zero point one, or one unit. Follow the gradient forward to climb fastest, or follow minus the gradient for gradient descent. |

## Scene 6: Summary & Credits (36.95 s, starts at 4:32.00)

| Scene Time | Film Time | Slot (s) | Audio (s) | Narration |
|---|---|---|---|---|
| 0:00.00 | 4:32.00 | 23.25 | 21.62 | To recap three core ideas. First, the gradient bundles both partial derivatives into one vector. Second, because directional slope is gradient dot u, the steepest climb follows the gradient with rate equal to its length. Third, the gradient is always perpendicular to level curves. |
| 0:23.25 | 4:55.25 | 13.70 | 8.70 | So even in thick fog, partial slopes along just two axes tell you the exact compass heading for the steepest climb. Thank you for watching. |

**Total Film Length: 5:08.95**
