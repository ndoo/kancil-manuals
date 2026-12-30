---
title: "Ignition System"
sidebar_position: 6
description: "EFI ECU, Ignition Timing, Specifications, SST, Tightening Torque"
---

<a id="ig-6"></a>

## EFI ECU

While referring to the EF section, check that the output from the EFI ECU is normal, using the SST (09842-97201-000).

### Characteristics of ECU Output

The following table shows the standard voltage or resistance at ECU.

<a id="dig00014-00000"></a>

<table>
  <thead>
    <tr><th>Item</th><th>Terminal</th><th>Condition</th><th>Standard<br />voltage or resistance</th><th>Remedies</th></tr>
  </thead>
  <tbody>
    <tr><td rowspan="2">Power supply</td><td>8 — 15, 18</td><td>At all times</td><td>Battery voltage</td><td>Check stop fuse in the relay box.</td></tr>
    <tr><td>9, 10 — 15, 18</td><td>Ignition switch is turned on.</td><td>Battery voltage</td><td>Check main relay in the fuse box.</td></tr>
    <tr><td>Ground group</td><td>14, 15, 52, 18 — Body</td><td>At all times</td><td>1 Ω or less</td><td>Check earth of wiring harness.</td></tr>
    <tr><td>Cam position sensor</td><td>36 — 60</td><td>While the engine is being cranked by the starter motor.</td><td>0.2 - 0.6 V (AC range)</td><td>Check cam position sensor.</td></tr>
    <tr><td>Ignition coil drive</td><td>46, 67, 68 — 18</td><td>Ignition switch is turned on.</td><td>3 V or less</td><td>Check ignition coil.</td></tr>
  </tbody>
</table>

:::note[NOTE]

- If the measured voltage or resistance will not conform to the specified value, check the wiring harness.
- If the trouble has not been solved by repairing the wire harness or parts, replace the EFI ECU.

:::

## Ignition Timing

![DIG00015-00011](../../figures/ed-de-a/ig/dig00015-00011.png)

1. Connect the test terminal and the ground terminal with a jumper wire of the diagnosis connector.
2. Connect a timing light to the timing light connection wire.

   :::note[NOTE]

   - Use a timing light which is capable of detecting the primary voltage.

   :::

3. Warm up the engine.
4. Check to see if the ignition timing mark of the crankshaft pulley is aligned with the indicator of the timing belt cover, using the timing light.

   Ignition Timing: B.T.D.C. 5 ± 2° / Idle speed

:::note[NOTE]

- No ignition timing adjustment is required.

:::

<a id="ig-7"></a>

## Specifications

<a id="dig00018-00000"></a>

<table>
  <tbody>
    <tr><td rowspan="2">Spark plug</td><td>Electrode gap</td><td>1.0 - 1.1 mm</td></tr>
    <tr><td>Insulation resistance</td><td>More than 20 MΩ</td></tr>
    <tr><td rowspan="2">Cam position sensor</td><td>Air gap</td><td>0.8 ± 0.5 mm</td></tr>
    <tr><td>Insulation resistance</td><td>1100 ± 150 Ω</td></tr>
    <tr><td colspan="2">Ignition timing</td><td>B.T.D.C 5 ± 2°/Idle speed</td></tr>
  </tbody>
</table>

## SST

<a id="dig00016-00000"></a>

| Shape | Part number | Part name | Remarks |
| --- | --- | --- | --- |
| ![DIG00016-00000-R2C1](../../figures/ed-de-a/ig/dig00016-00000-r2c1.png) | 09842-97201-000 | EFI computer check<br />sub-harness | |
| ![DIG00016-00000-R3C1](../../figures/ed-de-a/ig/dig00016-00000-r3c1.png) | 09991-87210-000<br />Engine control system<br />inspection sub harness | Shorting terminal T | [EF-4](./ef.md#ef-4) |

## Tightening Torque

<a id="dig00017-00000"></a>

<table>
  <thead>
    <tr><th rowspan="2">Tightening components</th><th colspan="2">Tightening torque</th><th rowspan="2">Remarks</th></tr>
    <tr><th>N·m</th><th>kgf-m</th></tr>
  </thead>
  <tbody>
    <tr><td>Spark plug × Cylinder head</td><td>14.7 - 21.6</td><td>1.5 - 2.2</td><td></td></tr>
    <tr><td>Cam position sensor × Cylinder head</td><td>8.0 ± 1.6</td><td>0.8 ± 0.16</td><td></td></tr>
    <tr><td>Ignition coil × Cylinder head cover</td><td>6.0 ± 1.8</td><td>0.6 ± 0.18</td><td></td></tr>
    <tr><td>Ignition coil cover × Cylinder head cover</td><td>5.5 ± 1.7</td><td>0.55 ± 0.17</td><td></td></tr>
  </tbody>
</table>
