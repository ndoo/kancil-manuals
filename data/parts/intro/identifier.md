import FastenerIdentifier from '@site/src/components/FastenerIdentifier';

Enter what you can see or measure on a loose bolt, screw, stud, nut or plug. The list shows which fasteners fit, where each one is used on the car, and the manual pages for that assembly. Leave a field alone when you are not sure of it.

<FastenerIdentifier />

## How to Measure

- **Thread diameter** is measured across the outside of the thread with a caliper. A used thread reads slightly small, so 5.8 mm is an M6 and 7.8 mm is an M8.
- **Pitch** is the distance from one thread crest to the next. Measure across ten crests and divide by nine, or use a thread gauge. An M12 wheel stud has a 1.5 mm pitch, where the manual's standard M12 bolt has 1.25 mm.
- **Length** of a bolt runs from the underside of the head to the tip, with any washer included, as the service manual draws it under [Identification Method by Part Numbers](../1990-2001/l200/em.md#em-119). A stud is measured from end to end.
- **Mark on the head** is the figure or the raised lines on a hexagon head. The manual's [identification table](../1990-2001/l200/em.md#method-identify-strength-division-of-bolts) draws each one, and also explains the recesses that mark a nut or a stud. Two raised lines mean 6T, and three mean 7T or 8T.

## How Sure Each Detail Is

Every card says where its details come from.

- A **size** is decoded from the part number, or printed in the catalogue. Many special parts numbered `90041` have no size recorded, so they appear under Possible matches once you enter a size.
- A **shape** is read from the catalogue drawing or follows from the number series. The drawings are small and schematic. Where a disc under the head could be either a flange or a loose washer, the card says so, and a shank drawn with a different thread extent does not rule a fastener out.
- A **pitch** is the standard one for the diameter unless the catalogue prints it.
- A **colour** is recorded for few fasteners. It comes from the catalogue or from photographs of parts sold under the same number. Toyota has supplied some numbers in both silver and yellow, and those are left blank. A replacement bought today may be plated differently from the original.
- A **spring** or **gasket** is listed when the drawing shows it in line with the fastener. It is a separate part with its own number.
