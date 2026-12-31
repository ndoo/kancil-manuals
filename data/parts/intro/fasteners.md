Bolts, screws, studs, nuts and plugs with a known size, sorted by type, thread and length. To find a fastener from its appearance, use the [Fastener Identifier](identifier.mdx), which also covers those with no size recorded.

## Reading a Standard Part Number

Standard bolts, studs and nuts carry their size in the part number, as the service manual shows under [Identification Method by Part Numbers](../1990-2001/l200/em.md#em-119). In `91111-40620` the second group reads strength division 4T, nominal diameter 06 mm and nominal length 20 mm. A nut such as `94111-40800` carries the strength division and the diameter only.

The Basis column says where a row's size comes from: `number` when it is decoded from the part number in this way, `series` when it is read from a number the manual does not explain, `catalogue` when the catalogue states it, and `measured` when it was taken from a part.

The screws numbered `93xxx` carry the diameter in tenths of a millimetre and the length, so `93540-14012` is 4.0 mm by 12 mm. That reading was checked against a published table of measured Toyota parts, where 32 of the 34 screws of this series that state a size agree with it. The first digit of the second group follows the finish: all 13 screws found with a `5` there are black, and those with a `1` are plated silver or yellow. The first group gives the shape:

| Number | Shape |
|---|---|
| `9321x`, `9322x`, `9323x` | Machine screw with a cross recess and a pan, countersunk or oval head |
| `9326x` | Machine screw with a pan washer head |
| `9331x` | Machine screw with a pan head and a spring washer, or a spring and a plain washer |
| `9338x` | Hexagon head with a cross recess and fitted washers |
| `93510`, `93540`, `93580` | Self-tapping screw with a pan, binding or hexagon head |
| `9356x` | Self-tapping screw with a pan washer head |
| `936xx` | Slotted wood screw |

Bolts numbered `91616`, `91656` and `91666` are the `91611`, `91651` and `91661` bolts with a slot cut in the tip, which clears paint and weld spatter from the thread as the bolt goes in. In a number such as `91611-G0816` a letter stands in place of the strength division, and the size follows as usual.

## Strength Divisions

The strength division is the minimum tensile strength in units of 10 kgf/mm², so a 6T bolt holds at least 60 kgf/mm². A hexagon bolt usually carries the figure embossed or stamped on the face of its head, and the manual's [identification table](../1990-2001/l200/em.md#method-to-identify-strength-division-of-bolts) draws each mark, including those for studs and nuts.

| Division | Mark on the bolt head | Minimum tensile strength | ISO 898-1 class that covers it | Typical material |
|---|---|---|---|---|
| 4T | `4`, or no mark | 40 kgf/mm² (392 MPa) | 4.8 (420 MPa) | Low-carbon steel, not heat treated |
| 5T | `5` | 50 kgf/mm² (490 MPa) | 5.8 (520 MPa) | Low or medium-carbon steel |
| 6T | `6`, or two embossed lines | 60 kgf/mm² (588 MPa) | 6.8 (600 MPa) | Medium-carbon steel |
| 7T | `7`, or three embossed lines | 70 kgf/mm² (686 MPa) | 8.8 (800 MPa) | Medium-carbon steel, quenched and tempered |

The tensile figures are those of the T classes in JIS B 1051 before its 2000 revision. The ISO column names the lowest common property class whose minimum tensile strength reaches the division, and the two systems test different properties, so the match is a substitute and never an identity. The materials are those usual for the covering ISO class. Three embossed lines also mark 8T, and a welded bolt or a stud without a mark is 4T.

All four divisions are plated carbon steel. Stainless A2-70 (SS304) has a minimum tensile strength of 700 MPa and a 0.2% proof stress of 450 MPa under ISO 3506-1, against 640 MPa for class 8.8, so it reaches 4T to 6T on tensile strength and falls short of 7T on proof stress. The manual's torque values are given for the steel bolts.

The Direct substitute column gives the metric thread, the pitch from the manual's torque table, the head, the ISO or DIN standard where one applies and the covering ISO class. An alternative follows where no ISO part matches: bolts with a fitted plain washer, whose washer has a JIS diameter, and tapping screws, whose thread is JIS. [Replacing a Fastener](identifier.mdx#replacing-a-fastener) explains the notation. Threads above M8 are fine pitch (M10 x 1.25, M12 x 1.25), where a hardware-store bolt is usually coarse. The Form column comes from the part family as Toyota's catalogue describes it, and it is blank where no description was found.

The manual's [tightening torque table](../1990-2001/l200/em.md#em-120) gives the standard torque for each division and diameter.

The Interchange column names Toyota where the same number is sold as a genuine Toyota part. Toyota and Daihatsu share the standard-part numbering, and a number without a Toyota entry was not found in the Toyota parts listing that was checked. Hino numbers are not listed, because no Hino catalogue could be read.

## Fasteners
