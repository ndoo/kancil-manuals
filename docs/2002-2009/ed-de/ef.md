---
title: "EFI System"
sidebar_position: 4
description: "System Description, Precautions, Wiring Diagram, Arrangement of EFI ECU Terminal, Trouble Shooting According to Diagnosis Code, Replacement of ECU, Inspection of Rotary ISC System, Inspection of Fuel System, Trouble Shooting According to Malfunction Phenomena, SSTs (Special Service Tools), Tightening Torque"
---

<a id="ef-2"></a>

## System Description

### Location of Electronic Control Parts

![DEF00002-00001](../../figures/ed-de-a/ef/def00002-00001.png)

### Systematic Diagram

#### Specification of System for Unleaded Gasoline

![DEF00003-00002](../../figures/ed-de-a/ef/def00003-00002.png)

<a id="ef-3"></a>

### Diagnosis System

#### Description

![DEF00005-00004](../../figures/ed-de-a/ef/def00005-00004.png)

A self-diagnosis system is built in the ECU. If any abnormality should occur in the signal systems of various sensors, the self-diagnosis system memorizes the malfunction code number in the ECU. In respect to important abnormalities, the check engine lamp at the instrument panel goes on, thus warning the driver of the abnormality.

When the abnormality is cleared, the check engine lamp goes out.

When the Test terminal of the diagnosis connector is connected with the earth terminal, the malfunction code number that has been memorized in the ECU will be indicated in a form of blinking of the check engine lamp in the instrument panel with the ignition switch turned “ON” position.

![DEF00006-00005](../../figures/ed-de-a/ef/def00006-00005.png)

#### Check Engine Lamp

1. When the ignition switch is turned on, the check engine lamp goes on.

   (The engine is under a stopped state.)

2. When the engine starts, the check engine lamp goes off.

   If the check engine lamp remains illuminated, it indicates that the diagnosis system has detected system malfunction.

<a id="ef-4"></a>

#### Readingout of Diagnosis Code <!-- Sic -->

![DEF00007-00006](../../figures/ed-de-a/ef/def00007-00006.png)

1. Initial conditions.
   1. Battery voltage of 11 volts or more.
   2. Throttle valve fully closed.
   3. All accessory switches turned OFF.
2. Reading out of diagnosis code by check engine lamp.
   1. Connect the terminal between the test terminal and the earth terminal with a jump wire as indicated in the illustration.
   2. Turn the ignition switch to the “ON” position. At this time, be careful not to start the engine.
   3. Read out the diagnosis code by observing the flashing number of the check engine lamp.

      ![DEF00008-00007](../../figures/ed-de-a/ef/def00008-00007.png)

   :::note[NOTE]

   - When system malfunction was detected, go to page [EF-19](#ef-19), “TROUBLE SHOOTING ACCORDING TO DIAGNOSIS SYSTEM”.
   - If the check engine lamp fails to blink, it is likely that the ECU is malfunctioning. Hence, proceed to the inspection of the diagnosis system circuit.

   :::

3. Reading out of diagnosis code with diagnosis tester (DS-21)

   Connect the diagnosis tester (DS-21) to the exclusive connector provided in front of the driver’s seat. Have the diagnosis code indicated by means of the “diagnosis check” function.

   ![DEF00009-00008](../../figures/ed-de-a/ef/def00009-00008.png)

#### Explanation of Diagnosis Codes

![DEF00010-00009](../../figures/ed-de-a/ef/def00010-00009.png)

1. Indication of normal code

   The engine check lamp glows for 0.25 second, right after the ignition switch has been turned ON. After a lapse of 0.25 second, the check engine lamp again glows for 0.25 second.

   Then, this pattern will be repeated.

2. Indication of malfunction code
   1. When a single malfunction code is indicated:

      The diagnosis code is composed of two digits. These two numbers are indicated by blinking of the check engine lamp. Four seconds after the ignition switch has been turned ON, the check lamp indicates first the number of the tens digit of the diagnosis code by glowing the same times as the number. The lamp glows for 0.5 second each time and then it is extinguished for 0.5 second. After a pause of 1.5 seconds, the check lamp indicates the number of the units digit of the diagnosis code by glowing the same times as the number. The lamp glows for 0.5 second each time and then it is extinguished for 0.5 second. Then, this pattern will be repeated after a pause of 4 seconds.

      ![DEF00011-00010](../../figures/ed-de-a/ef/def00011-00010.png)

   <a id="ef-5"></a>

   2. When plural malfunction codes are indicated:

      In cases where plural malfunction codes have been detected, the two-digit diagnosis codes are indicated in the sequence of the code number, starting from a smaller number. Each diagnosis code is indicated in the above described pattern. A pause of 2.5 seconds occurs between the outputs of respective diagnosis codes, thus separating one from the others. After all of the plural diagnosis codes that have been detected are indicated, the check engine lamp is extinguished for four seconds. Then, the detected plural diagnosis codes will be indicated again.

      ![DEF00012-00011](../../figures/ed-de-a/ef/def00012-00011.png)

3. Canceling method of diagnosis code
   1. Erasure by disconnecting EFI fuse

      To erase the diagnosis codes memorized in the ECU after malfunctions have been repaired, disconnect the EFI fuse from the relay block for at least 30 seconds with the ignition switch turned OFF.

      [When ambient temperature is about 20°C.]

      ![DEF00013-00012](../../figures/ed-de-a/ef/def00013-00012.png)

      :::note[NOTE]

      - After the diagnosis codes have been read, remove the SST at the check connector.
      - It is possible to complete this erasing for approximately 30 seconds. In some cases, however, it may take longer.

        Furthermore, the erasing can be made by disconnecting the circuit, such as the battery power supply and fusible link. In cases where the battery terminal is to be disconnected, record the radio channels in advance. After completion of the operation, set the radio channels the same as before.

      :::

      ![DEF00014-00013](../../figures/ed-de-a/ef/def00014-00013.png)

   2. Erasure by diagnosis tester (DS-21)

      Connect the diagnosis tester (DS-21) to the exclusive connector provided in front of the driver’s seat. Erase the diagnosis codes by the “malfunction code erasing function” of the “individual function.”

<a id="ef-6"></a>

### Summary of Trouble Shootings

#### How to Perform Trouble Shooting

The engine control system is provided with a diagnosis function which diagnoses malfunctioning sections. This function gives important clues in carrying out the trouble shooting. Please follow the following flow chart given below to grasp the malfunction phenomena. If you can not grasp the phenomena, assume the possible causes and carry out various checks to pinpoint the causes. In this way, you can perform systematic, effective repairs.

The diagnosis of this system is equipped with a battery backup function (a function whereby power is supplied for the diagnosis memory even when the ignition switch is turned OFF).

![DEF00015-00000](../../figures/ed-de-a/ef/def00015-00000.png)

<a id="ef-7"></a>

#### Diagnosis Through Inquiries

The diagnosis through inquiries is to collect information from the customer before confirming the malfunction phenomena. The diagnosis through inquiries proves to be very important clues in reproducing malfunction phenomena.

Since the information obtained by the diagnosis through inquiries is referred to during the trouble shooting, it is imperative to make an inquiry of the customer, centering on the items related to the malfunction, instead of simply carrying out the diagnosis through inquiries.

#### Confirmation, Record and Erasure of Diagnosis Code

When the diagnosis abnormality code is indicated, confirm whether the malfunction took place in the system or is taking place now. Also it is necessary to check any relation between the code and the reproduced malfunction. For this purpose, the diagnosis code should be indicated twice; in other words before and after the confirmation of the phenomena.

#### Confirmation of Reproduction of Malfunction Phenomena

In carrying out the trouble shooting, it is imperative to reproduce the malfunction phenomena by creating conditions and environments similar to the situation where the malfunction took place, based on the information obtained by the diagnosis through inquiries. As for the phenomenon that is hard to be reproduced, it is most important to try to reproduce it patiently by applying external factors, such as vibration (moving wire harnesses or relays by hand), heat (applying hot wind) and water (giving humidity).

Moreover, if you presume sections (parts) which may have caused the malfunction, connect a tester, etc. to them and check to see if the malfunction takes place, you can evaluate whether the sections (parts) are functioning properly or not, too.

#### Basic Check

![DEF00019-00014](../../figures/ed-de-a/ef/def00019-00014.png)

#### A. Hints for Basic Check

1. In most cases, engine troubles are attributable to systems other than the EFI system.
   1. Battery voltage, fuse blown or fusible link blown.
   2. Body earth.
   3. Fuel leakage, fuel filter clogged or fuel pump malfunctioning.
   4. Spark plugs faulty, ignition coil faulty, or ignition timing adjusted improperly.
   5. Admission of air.

<a id="ef-8"></a>

2. Most of troubles related to the EFI system are merely caused by poor wire connections.

   Ensure that connectors are connected securely.

   Check connectors, being careful as to the following points.

   ![DEF00020-00015](../../figures/ed-de-a/ef/def00020-00015.png)

   1. Visually inspect that terminals are not bent.
   2. Ensure that connectors are securely connected and locked.
   3. Check to see if the malfunction phenomenon takes place when applying light vibration to the connector or the wire connected to the connector.

#### B. Check to See If Diagnosis Detects Malfunction Code.

![DEF00021-00016](../../figures/ed-de-a/ef/def00021-00016.png)

1. Check of diagnosis code.

   When the engine starts, the check engine lamp in the combination meter remains illuminated. It indicates that the diagnosis has detected system malfunctions.

2. Read out the diagnosis code.

   :::note[NOTE]

   - See page [EF-4](#ef-4).
   - When system malfunction has been detected, proceed to page [EF-20](#ef-20), “TROUBLE SHOOTING ACCORDING TO DIAGNOSIS SYSTEM”.

   :::

#### C. Check of Power Supply Circuit

1. Check the fuses and fusible link.

   If the fuses are blown out, be sure to perform the trouble shooting.

   ![DEF00022-00017](../../figures/ed-de-a/ef/def00022-00017.png)

2. Check the EFI main relay.

   ![DEF00023-00018](../../figures/ed-de-a/ef/def00023-00018.png)

   (a) Turn the ignition switch to the “ON” position. Check to see if the relay emits an operating sound.

   (b) Remove the EFI main relay from the relay box.<br />
   Check that there is continuity between the terminals 1 and 2.<br />
   Specified Resistance: 74 - 117 Ω

   ![DEF00024-00019](../../figures/ed-de-a/ef/def00024-00019.png)

   (c) Check that there is continuity between the terminals 3 and 4 when a voltage of 12 V is applied to across the terminals 1 and 2.

   :::note[NOTE]

   - Even when the trouble has not been solved by repair-

   :::

<a id="ef-9"></a>

3. Check the fuel pump relay.

   ![DEF00025-00020](../../figures/ed-de-a/ef/def00025-00020.png)

   (a) When the ignition switch is set to the “ON” position, check to see if the relay emits an operating sound.

   (b) Remove the fuel pump relay from the relay box.<br />
   Check that there is continuity between the terminals 1 and 2.<br />
   Specified Resistance: 74 - 117 Ω

   (c) Check that there is continuity between the terminals 3 and 4 when a voltage of 12 V is applied to across the terminals 1 and 2.

#### D. Inspection of Ignition System

1. Spark check

   ![DEF00028-00023](../../figures/ed-de-a/ef/def00028-00023.png)

   1. Connect the spark plug and harness to the ignition coil. Ground the plug to the cylinder head cover.
   2. Check to see if the spark is emitted at each spark plug while cranking the engine.

   :::warning[WARNING]

   - Since there is the possibility that you may have strong shock during the spark check, never allow your body to contact the vehicle body.

   :::

2. After the engine has warmed up, install a timing light, as shown in the right figure.

   ![DEF00029-00024](../../figures/ed-de-a/ef/def00029-00024.png)

   :::note[NOTE]

   - Use a timing light which is capable of detecting the primary voltage.

   :::

<a id="ef-10"></a>

3. Confirm that the timing mark of the crankshaft pulley is located within the width of the indicator of the timing belt cover.<br />
   Specified Value: 5° ± 2° BTDC/ idle rpm

   ![DEF00030-00025](../../figures/ed-de-a/ef/def00030-00025.png)

   :::note[NOTE]

   - Connect the test terminal and the earth terminal with a jump wire of the diagnosis connector.

   :::

4. Remove the ignition coils and the spark plugs.

   ![DEF00031-00026](../../figures/ed-de-a/ef/def00031-00026.png)

5. Visually inspect the spark plug for electrode wear, thread or insulator damage.

6. Measure the electrode gap, using a plug gap gauge.<br />
   Specified Value: 1.0 - 1.1 mm

   :::note[NOTE]

   - f<!-- sic --> the gap fails to conform to the specification, replace the plug.

   :::

#### E. Inspection of Compression Pressure

1. Warm up the engine.

   ![DEF00032-00027](../../figures/ed-de-a/ef/def00032-00027.png)

2. With the IG switch turned OFF, remove all of the IG coils and spark plugs.
3. Temporarily remove the main relay and fuel pump relay.
4. Insert a compression gauge into the spark plug hole.
5. Depress the accelerator pedal fully.
6. While cranking the engine, measure the compression pressure.<br />
   Minimum Value: 15.90 - 16.50 Bar<br />
   1590 - 1650 kPa<br />
   400 rpm. (Difference between cylinders is less than 147 kPa.)

   ![DEF00033-00028](../../figures/ed-de-a/ef/def00033-00028.png)

   :::note[NOTE]

   - Be sure to use a fully-charged battery. Also, the measurement should be performed in the shortest possible length of time.

   :::

#### F. Inspection of Fuel Flow

1. Loosen the hose band at the fuel pipe. Then remove the fuel hose from the fuel pipe.
2. Connect a suitable fuel hose (about 2 meter long) to the fuel pipe.

   ![DEF00034-00029](../../figures/ed-de-a/ef/def00034-00029.png)

3. Insert one end of the fuel hose in a measuring cylinder.

   :::caution[CAUTION]

   - The fuel pressure of the fuel line is approximately 294 kPa. Hence, be sure to gradually remove the pipe so as to prevent fuel from splashing.
   - Since the fuel will flow out, be certain to place a suitable container or cloth under the fuel pipe so that no fuel may get to the resin or rubber parts of the vehicle.

   :::

<a id="ef-11"></a>

4. Temporarily remove the fuel pump relay. Then, connect the terminal with a jump wire as illustration.

   ![DEF00035-00030](../../figures/ed-de-a/ef/def00035-00030.png)

5. Turn the ignition switch to the “ON” position for 10 seconds. Then, turn off the ignition switch.
6. Measure the amount of fuel collected in the measuring cylinder.<br />
   Specified Amount of Fuel: 110 ml or more

   :::note[NOTE]

   - Check to see if leakage is present at the fuel lines. Also, check the fuel lines for deformation or choking.

   :::

#### G. Inspection of Fuel Pressure

1. Install a fuel pressure gauge between the delivery pipe and the main pipe.

   ![DEF00036-00031](../../figures/ed-de-a/ef/def00036-00031.png)

2. Turn the ignition switch to the “ON” position.
3. Check to see if the fuel pressure conforms to the specified pressure.<br />
   Specified Value: 2.89 \~ 2.99 kgf/cm²<br />
   289 \~ 299 kPa

   :::note[NOTE]

   - If the fuel pressure is less than the specification, check the fuel pump.

   :::

   ![DEF00037-00032](../../figures/ed-de-a/ef/def00037-00032.png)

#### H. Inspection of Fuel Injectors

1. Using a sound scope, check to see if each injector emits an operating sound when the engine is being started or cranked.

   :::note[NOTE]

   - If a sound scope is not available, apply a screwdriver or the like to the injector. So you can feel an operating vibration.
   - If the injector emits no operating sound, check the wiring or connectors.Then, perform the following procedure.

   :::

   ![DEF00038-00033](../../figures/ed-de-a/ef/def00038-00033.png)

2. Disconnect the injector connector of the engine wire.
3. Remove the fuel delivery pipe. Then, remove the injectors.

   :::note[NOTE]

   - Be sure to place a cloth or the like so as to prevent fuel from splashing.

   :::

4. Measure the resistance between the terminals of each injector.<br />
   Specified Resistance: 12.5 Ω (at 20°C)

   :::note[NOTE]

   - If the resistance is not within the specification, replace the injector.
   - If the resistance will conform to the specification, perform the following procedure.

   :::

5. Remove the fuel pump relay.

<a id="ef-12"></a>

6. Using a test lamp (12V 6W), check to see if the lamp will illuminate as illustration when the engine is being cranked.<br />
   If not, check the wiring harness and ECU output.

   ![DEF00039-00034](../../figures/ed-de-a/ef/def00039-00034.png)

7. Turn the ignition switch to the “OFF” position.
8. Using a suitable string or wire, connect the injector and the fuel delivery pipe, as indicated in the figure.

   ![DEF00040-00035](../../figures/ed-de-a/ef/def00040-00035.png)

9. Connect the terminal with a jump wire as indicated in the uppermost illustration on page [EF-11](#ef-11).

<!-- sic: the print has no step 10 -->

11. Turn the ignition switch to the “ON” position.
12. Connect the SST wire to the battery terminal for 15 seconds.

    ![DEF00041-00036](../../figures/ed-de-a/ef/def00041-00036.png)

    :::warning[WARNING]

    - Be sure to use hose bands at the joint section between hoses and pipes, etc. so that the hose may not be disconnected unexpectedly.
    - Utmost care must be exercised so that no spark may be emitted when connecting the SST to the battery. Furthermore, be sure to place the battery on the windward side and as far away as possible from the measuring cylinder. Moreover, never conduct this operation in a tightly-closed room.

    :::

13. Measure the amount of fuel collected in the measuring cylinder.<br />
    Specified Amount of Fuel: Approx. 35 - 43 ml<br />
    Variation Between Injectors: 5 ml or less

    ![DEF00042-00037](../../figures/ed-de-a/ef/def00042-00037.png)

    :::note[NOTE]

    - Attach a suitable vinyl hose to the tip-end of the injector so as to prevent fuel from splashing.
    - Conduct the measurement two or three times for each injector.
    - Before the injector is pulled out, make certain to turn off the ignition switch.
    - When removing the injector, use a suitable cloth or the like so as to prevent fuel from splashing.
    - Prior to the test, perform air bleeding for the fuel hose.

    :::

    ![DEF00043-00038](../../figures/ed-de-a/ef/def00043-00038.png)

14. Check to see if any fuel leakage is present from the injector nozzle, when the SST wire is removed from the battery terminal.<br />
    Specification: Less than one drop of fuel per minute

    :::note[NOTE]

    - If the leakage exceeds the specified value, replace the injector.

    :::

<a id="ef-13"></a>

15. Turn OFF the ignition switch.

    ![DEF00044-00039](../../figures/ed-de-a/ef/def00044-00039.png)

16. Install the injector grommet and O-ring to the injectors.

    :::note[NOTE]

    - Install a new O-ring to the O-ring seal section.

    :::

17. Install the injectors and the fuel delivery pipe.

    ![DEF00045-00040](../../figures/ed-de-a/ef/def00045-00040.png)

    :::note[NOTE]

    - After completion of the assembling, ensure that the injector can be turned smoothly by your hand, although there is a slight resistance due to friction.
    - Make sure that the connector of the injector is located at the outside of the engine and is directed in a horizontal direction.

    :::

#### I. Inspection of Idling Revolution

1. Warm up the engine completely.

   :::note[NOTE]

   - Turn off the all electrical accessory switches.
   - The transmission control lever should be in the N or P range.

   :::

   ![DEF00047-00042](../../figures/ed-de-a/ef/def00047-00042.png)

2. Connect a tachometer to the tachometer terminal and the earth terminal at the diagnosis connector.
3. Check to see if the idling revolution conforms to the specification when the engine water temperature is higher than 80°C.<br />
   Specified Value:

   | ED-DE series | |
   | :---: | :---: |
   | A/T | 850 ± 50 rpm |

   :::note[NOTE]

   - The engine revolution is given here for your reference during the check. It is not necessary to carry out the adjustment.

   :::

#### J. Inspection of Rotary ISC Valve.

1. Connect a tachometer to the terminal of the diagnosis connector.
2. Check to see is<!-- sic --> the fast idle revolution speed is within the reference value.<br />
   Reference Value: Around 1300 - 1900 rpm/25°C

   :::note[NOTE]

   - The fast idle revolution speed can not be adjusted to the specification. If the revolution speed will not conform to the reference value, perform the inspection of the auxiliary air system, following the procedure given below.

   :::

<a id="ef-14"></a>

3. Remove the air cleaner case from the cylinder head cover.

   ![DEF00048-00043](../../figures/ed-de-a/ef/def00048-00043.png)

4. Start the engine. Check that there is air continuity at the auxiliary air port under the following conditions.
   - Apply your finger to the auxiliary air port. Ensure that the engine speed drops.

   :::note[NOTE]

   - If the auxiliary air system exhibits malfunction, replace the throttle body.

   :::

<a id="ef-15"></a>

## Precautions

1. When resistance or voltage measurement is conducted at the connector section, insert a measuring probe from the back of the connector, being very careful not to damage the harness of terminal connections.

   ![DEF00053-00047](../../figures/ed-de-a/ef/def00053-00047.png)

   In the case of water-proof type connector, a measurement is conducted at the connector section with the measuring probe put into contact with the terminal at the connection side of the connector. Be very careful not to apply excessive force to the terminal at the connector side.

   As an alternative method, insert a male or female terminal into the connector terminal or connect an adequate attachment.

   ![DEF00054-00048](../../figures/ed-de-a/ef/def00054-00048.png)

2. The fuel line at the high-pressure side is pressurized to a fuel pressure of about 250 kPa. Therefore, a large amount of gasoline flows out when parts of the fuel line are disconnected. Hence, take the following countermeasures.

   :::warning[WARNING]

   - Be sure to release the inner pressure of the fuel tank by removing the fuel filler cap in advance.

   :::

   ![DEF00055-00049](../../figures/ed-de-a/ef/def00055-00049.png)

3. Tachometer connection<br />
   Connect the tachometer probe to the measuring terminal of the diagnosis connecter<!-- sic -->.

   :::caution[CAUTION]

   - This does not apply if your tachometer is a pick-up type.
   - Never allow the tachometer probe to touch the ground, for it could result in damage to the ignitor and/or ignition coil.
   - Some kinds of tachometers may not be suited for the ignition system of the vehicle. Therefore, ensure that your tachometer is compatible with the ignition system of the vehicle.

   :::

   ![DEF00056-00050](../../figures/ed-de-a/ef/def00056-00050.png)

4. Precautions during oxygen sensor handling

   1. Do not drop the oxygen sensor or hit it to other objects.
   2. Do not immerse the sensor in water or do not cool it by water.

5. Do not open the cover of the ECU proper.<br />
   (Failure to observe this caution could cause ECU malfunction.)

   ![DEF00057-00051](../../figures/ed-de-a/ef/def00057-00051.png)

<a id="ef-16"></a>

6. Before disconnecting or re-connecting the connector of the ECU proper of the EFI system, be sure to turn off the ignition switch and all accessory switches. Also, disconnect the battery ground cable from the battery negative terminal.<br />
   Failure to observe this caution could cause ECU malfunction.

   ![DEF00058-00052](../../figures/ed-de-a/ef/def00058-00052.png)

7. Never apply strong impacts to the EFI parts. Pay utmost attention during the installation/removal.<br />
   Especially, special caution must be exercised as to the handling of the ECU.
8. When installing the battery, care must be exercised not to mistake the battery polarity.

   :::caution[CAUTION]

   - A battery of 12 volts for automotive use must be used.

   :::

9. When the voltage or resistance of the ECU is measured during the check, never touch terminals other than the specified terminals. Failure to observe this caution could cause ECU malfunction.
10. When the system is checked on a rainy day, be very careful not to allow water to get into connectors and/or terminals.<br />
    Also, when the engine compartment is washed, prevent water from getting to the EFI-related parts and wiring connectors.

    ![DEF00059-00053](../../figures/ed-de-a/ef/def00059-00053.png)

11. Every EFI part should be replaced as an assembly.
12. When disconnecting or re-connecting the wiring connector, care must be exercised as to the following points.
    1. Carefully observe the shape of the lock prior to the disconnection/connection.
    2. Release the lock. Then, disconnect the connector.

    :::note[NOTE]

    - When disconnecting the connector, be sure to hold the connector holder, not to pull the wire.

    :::

    3. Insert the connector, until the lock is engaged completely.
    4. Be sure to keep the number of disconnection/re-connection of the connector at a minimum level.

<a id="ef-17"></a>

## Wiring Diagram

### Specifications of System for Unleaded Gasoline

![DEF00061-00054](../../figures/ed-de-a/ef/def00061-00054.png)

<a id="ef-18"></a>

## Arrangement of EFI ECU Terminal

![DEF00063-00056](../../figures/ed-de-a/ef/def00063-00056.png)

### Connector a

<a id="def00064-00000"></a>

| No. |  | Contents of connection |
|---|---|---|
| 13 | VC | Pressure sensor power supply |
| 14 | E2 | Sensor ground |
| 15 | E1 | Sensor system ground |
| 16 | — |  |
| 17 | — |  |
| 18 | E01 | Power supply system ground |
| 19 | — |  |
| 20 | #30 | Injector (#3 cylinder) |
| 21 | #20 | Injector (#2 cylinder) |
| 36 | N+ | Cam angle sensor (+) |
| 37 | — |  |
| 38 | PIM | Pressure sensor signal |
| 39 | OX | Oxygen sensor / Variable resister<!-- sic --> sensor |
| 40 | — |  |
| 41 | VTH | Linear throttle sensor |
| 42 | — |  |
| 43 | — |  |
| 44 | — |  |
| 45 | ISC | Rotary ISC |
| 46 | IG1 | Ignition signal (#1 cylinder) |
| 47 | #10 | Injector (#1 cylinder) |
| 60 | N- | Cam angle sensor (-) |
| 61 | — |  |
| 62 | THW | Coolant temperature sensor |
| 63 | THA | Intake air temperature sensor |
| 64 | KNK | Knock sensor |
| 65 | — |  |
| 66 | — |  |
| 67 | IG3 | Ignition signal (#3 cylinder) |
| 68 | IG2 | Ignition signal (#2 cylinder) |
| — | — |  |
| — | — |  |

### Connector B

<a id="def00065-00000"></a>

| No. |  | Contents of connection |
|---|---|---|
| 6 | — |  |
| 7 | MGC | A/C Magnet clutch relay |
| 8 | BAT | Memory back-up supply |
| 9 | +B2 | Power supply |
| 10 | +B1 | Power supply |
| 11 | — |  |
| 12 | SIO | Diagnosis tester |
| 27 | FC2 | Fuel pump relay (Without IMB.) |
| 28 | RFAN | Radiator fan relay |
| 29 | REV | Engine speed signal |
| 30 | SPD | Vehicle speed sensor |
| 31 | T | Test terminal |
| 32 | H/L | Tail lamp switch |
| 33 | — |  |
| 34 | ACSW | A/C switch |
| 35 | ACEN | A/C volume |
| 52 | E21 | Sensor ground |
| 53 | W | Check engine lamp |
| 54 | VF | VF monitor terminal |
| 55 | BLW | Cooling blower switch |
| 56 | A/T | Neutral start switch |
| 57 | DEF | Defogger switch |
| 58 | AUX | Variable Resistor |
| 59 | ACEV | A/C Evaporator temp. sensor |

### Connector C

<a id="def00066-00000"></a>

| No. |  | Contents of connection |
|---|---|---|
| 1 | — |  |
| 2 | — |  |
| 3 | — |  |
| 4 | — |  |
| 5 | — |  |
| 22 | — |  |
| 23 | — |  |
| 24 | — |  |
| 25 | — |  |
| 26 | — |  |
| 48 | — |  |
| 49 | — |  |
| 50 | — |  |
| 51 | — |  |

<a id="ef-19"></a>

## Trouble Shooting According to Diagnosis Code

### Preparation of Trouble Shooting with SST

The EFI unit can be checked by measuring the resistance or voltage at the SST terminals.

1. Disconnect the battery ground cable from the negative (-) terminal of the battery.

   :::caution[CAUTION]

   - Be sure to memorize the malfunction code before disconnecting the battery cable. Otherwise the malfunction code(s) will be erased by disconnecting the battery cable.

   :::

   ![DEF00067-00057](../../figures/ed-de-a/ef/def00067-00057.png)

2. Disconnect the wire harness connectors from the EFI ECU connectors at the cowl side of the passenger seat.

   ![DEF00068-00058](../../figures/ed-de-a/ef/def00068-00058.png)

3. Connect the following SST between the wire harness connectors and the EFI ECU connectors.

   SST: 09842-97201-000

4. Reconnect the battery ground cable to the negative (-) terminal of the battery.

   :::caution[CAUTION]

   - When disconnecting or reconnecting the EFI ECU connectors, be sure to disconnect the battery ground cable from the negative (-) terminal of the battery with the ignition switch and all accessory switches in the off state.
   - When installing a new battery, care must be exercised not to mistake the battery polarity. Failure to observe this caution could cause ECU malfunction.
   - Before using the SST, be sure to check to see if short or open wire exists between the terminals of the SST.

   :::

<a id="ef-20"></a>

### Diagnosis Code Table

When the diagnosis system detects malfunctions, the check engine lamp will go on even if the diagnosis connector test terminal is not connected to the earth terminal.

<a id="def00070-00059"></a>

| Code No. | Number of flashing | Diagnosis item | Diagnosis contents | Trouble area | See page |
|---|---|---|---|---|---|
| Flashing | ![DEF00070-00059-R2C2](../../figures/ed-de-a/ef/def00070-00059-r2c2.png) | Normal | — | — | — |
| 13 | ![DEF00070-00059-R3C2](../../figures/ed-de-a/ef/def00070-00059-r3c2.png) | Cam angle<br />sensor<br />signal | • When the input signal from the cam angle sensor circuit exhibits open wire or short circuit. | 1. Cam angle sensor circuit<br />2. Cam angle sensor | [EF-21](#ef-21) |
| 18 | ![DEF00070-00059-R4C2](../../figures/ed-de-a/ef/def00070-00059-r4c2.png) | Knock<br />sensor<br />signal | • When the input signal from the knock sensor circuit exhibits open wire or short circuit. | 1. Knock sensor circuit<br />2. Knock sensor | [EF-23](#ef-23) |
| 21 | ![DEF00070-00059-R5C2](../../figures/ed-de-a/ef/def00070-00059-r5c2.png) | Oxygen<br />sensor<br />signal | • When the input signal from the oxygen sensor circuit exhibits open wire or short circuit. | 1. Oxygen sensor circuit<br />2. Oxygen sensor<br />(Only for NON-LEAD Spec) | [EF-25](#ef-25) |
| 31 | ![DEF00070-00059-R6C2](../../figures/ed-de-a/ef/def00070-00059-r6c2.png) | Pressure<br />sensor<br />signal | • When the input signal from the pressure sensor circuit exhibits open wire or short circuit. | 1. Pressure sensor circuit<br />2. Pressure sensor | [EF-28](#ef-28) |
| 41 | ![DEF00070-00059-R7C2](../../figures/ed-de-a/ef/def00070-00059-r7c2.png) | Linear<br />throttle<br />sensor<br />signal | • When the input signal from the linear throttle sensor circuit exhibits open wire or short circuit | 1. Linear throttle sensor circuit<br />2. Linear throttle sensor | [EF-30](#ef-30) |
| 42 | ![DEF00070-00059-R8C2](../../figures/ed-de-a/ef/def00070-00059-r8c2.png) | Coolant<br />temperature<br />signal | • When the input signal from the engine coolant temperature sensor circuit exhibits open wire or short circuit. | 1. Coolant temp. sensor circuit<br />2. Water temperature sensor | [EF-31](#ef-31) |
| 43 | ![DEF00070-00059-R9C2](../../figures/ed-de-a/ef/def00070-00059-r9c2.png) | Intake<br />air temp.<br />signal | • When the input signal from the intake air temperature sensor circuit exhibits open wire or short circuit. | 1. Air temperature sensor circuit<br />2. Air temperature sensor | [EF-33](#ef-33) |
| 44 | ![DEF00070-00059-R10C2](../../figures/ed-de-a/ef/def00070-00059-r10c2.png) | A/C evapo.<br />temperature<br />sensor<br />signal | • When the input signal from the A/C evapo. temperature sensor circuit exhibits open wire or short circuit. | 1. A/C evaporator temperature sensor circuit<br />2. A/C evaporator temperature sensor | [EF-35](#ef-35) |
| 51 | ![DEF00070-00059-R11C2](../../figures/ed-de-a/ef/def00070-00059-r11c2.png) | Switch<br />signal | • With terminal T shorted, when one of the following states is detected:<br />The idle switch “OFF,” or the A/C switch “ON,” or the neutral start switch “ON.”<br />However, no memorizing will take place. | 1. A/C switch circuit<br />2. A/C switch<br />3. Linear throttle sensor circuit<br />4. Linear throttle sensor<br />5. Neutral start switch circuit<br />6. Neutral start switch. | [EF-37](#ef-37) |
| 52 | ![DEF00070-00059-R12C2](../../figures/ed-de-a/ef/def00070-00059-r12c2.png) | Vehicle<br />speed<br />sensor<br />signal | • When the input signal from the vehicle speed sensor circuit exhibits open wire or short circuit. | 1. Vehicle speed sensor circuit<br />2. Vehicle speed sensor | [EF-39](#ef-39) |

<a id="ef-21"></a>

### Diagnosis Code No. 13

#### Cam Angle Sensor & Circuit

![DEF00071-00060](../../figures/ed-de-a/ef/def00071-00060.png)

**When no Ne signal is inputted even once while cranking is continued for several seconds with the accelerator pedal in a non-depressed state:**

**However, please remember that this code is outputted on the assumption that the pressure sensor and idle switch systems are functioning properly. If the codes related to these systems are outputted simultaneously, perform checks for these codes first.**

![DEF00072-00061](../../figures/ed-de-a/ef/def00072-00061.png)

1. Check of cam angle sensor

   1. Disconnect the connector of the cam angle sensor.
   2. Check that there is the specified resistance between the respective terminals of the cam angle sensor.

      Specified Value: 950 - 1250 Ω at 20°C

      :::note[NOTE]

      - If the resistance will not conform to the specification, replace the cam angle sensor. Refer to the IG section.

      :::

   <a id="ef-22"></a>

   3. Temporarily remove the EFI main relay at the relay box.

      ![DEF00073-00000](../../figures/ed-de-a/ef/def00073-00000.png)

   4. Check that there is a voltage between the terminals of the cam angle sensor when the engine is being cranked.

      Specified Value: 3 - 6 V (AC)

      :::note[NOTE]

      - The generating voltage should be measured, using the AC range of a volt meter.
      - f<!-- sic --> the measured value does not conform to the specification, adjust the gap. See the IG section.

      :::

      ![DEF00074-00062](../../figures/ed-de-a/ef/def00074-00062.png)

#### Reference

1. Prepare an oscilloscope.
2. Connect a probe to the respective terminals.
3. Check to see if a signal shown in the graph appears at the terminals when the engine is being cranked.

   :::note[NOTE]

   - If not, check the air gap of the signal generator.<br />Refer to the IG section of the service manual.

   :::

2. Check the wire harness and ground earth.

   ![DEF00075-00063](../../figures/ed-de-a/ef/def00075-00063.png)

   1. Check to see if the earth bolt exhibits looseness or corrosion.

   2. Connect the wire harness connector to the connector of the cam angle sensor.

      ![DEF00076-00064](../../figures/ed-de-a/ef/def00076-00064.png)

   3. Connect the SST between the ECU connectors and the wire harness connectors.

      :::note[NOTE]

      - Refer to page [EF-19](#ef-19), “Preparation of trouble shooting with SST”.
      - At this time, disengage the connector between the SST and the EFI ECU.<br />SST: 09842-97201-000

      :::

   4. Measure the resistance between the SST terminals 36 and 60.

      Specified Value: 950 - 1250 W at 20°C

      :::note[NOTE]

      - If the trouble has not been solved by repairing the wire harness or parts, then, proceed to page [EF-41](#ef-41), Replacement of ECU.

      :::

<a id="ef-23"></a>

### Diagnosis Code No. 18

#### Knock Sensor & Circuit

![DEF00077-00065](../../figures/ed-de-a/ef/def00077-00065.png)

**When the signal from the knock sensor exceeds the voltage preset according to the engine revolution speed continuously for more than a certain length of time while accelerating at a certain engine revolution speed of 2000 rpm or more:**

![DEF00078-00066](../../figures/ed-de-a/ef/def00078-00066.png)

1. Check to see if the connector is connected properly.

2. Inspection of wiring harness

   ![DEF00079-00067](../../figures/ed-de-a/ef/def00079-00067.png)

   1. Connect the SST between the ECU connectors and the wire harness connectors.

      SST: 09842-97201-000

   <a id="ef-24"></a>

   2. Ensure that the waveform indicated in the figure will be observed when the probes of the oscilloscope are connected to the terminals 64 and 15 of the SST while the engine is idling.

      ![DEF00080-00068](../../figures/ed-de-a/ef/def00080-00068.png)

      :::note[NOTE]

      - The waveform at the time of racing becomes greater than that at the time of idling.

      :::

      ![DEF00081-00069](../../figures/ed-de-a/ef/def00081-00069.png)

3. Inspection of knock sensor unit

   ![DEF00082-00070](../../figures/ed-de-a/ef/def00082-00070.png)

   1. Turn off the ignition switch.
   2. Disconnect the connector of the knock sensor.
   3. Remove the knock sensor unit from the cylinder block.

   :::note[NOTE]

   - In cases where the knock sensor is normal, the resistance will become infinity.
   - If the trouble has not been solved by repairing the wire harness or the knock sensor, then proceed to page [EF-42](#ef-42), Replacement of ECU.

   :::

   :::caution[CAUTION]

   - When installing the knock sensor to the engine block, never use an impact wrench, etc. If an excessive impact is applied to the knock sensor, it will cause malfunction.

   :::

<a id="ef-25"></a>

### Diagnosis Code No. 21 Oxygen Sensor & Circuit

![DEF00083-00071](../../figures/ed-de-a/ef/def00083-00071.png)

When the signal from the oxygen sensor never becomes rich under a condition where the engine revolution speed has been kept at 3000 rpm or more and the power switch has been turned ON after the engine has warmed up:

![DEF00084-00072](../../figures/ed-de-a/ef/def00084-00072.png)

However, this code is emitted on the assumption that the pressure sensor system and water temperature sensor system are functioning normally. Therefore, when the codes No. 31 and 42 are simultaneously outputted, it is necessary to repair those systems first and, then, let the ECU carry out the diagnosis.

1. Inspection of oxygen sensor circuit

   1. Warm up the engine completely.
   2. Connect the test terminal and the earth terminal with a jump wire at the diagnosis connector.
   3. Keep the engine revolution speed at 3000 rpm for four minutes so as to warm up the oxygen sensor.
   4. Measure the voltage between the VF terminal and the earth terminal as illustration while keeping the engine revolution speed at 1200 rpm or more.<br />
      Specified Voltage: 0 ⇆ 5 V

   <a id="ef-26"></a>

   5. While keeping the engine revolution speed at 3000 rpm, count how many times the pointer of the voltmeter swings within 10 seconds.<br />
      8 times or more: Normal<br />
      0 - 7 times: Proceed to the following step.

      ![DEF00085-00073](../../figures/ed-de-a/ef/def00085-00073.png)

      :::note[NOTE]

      - There are cases where the measurement can not be conducted with a tester having a low reaction speed.

      :::

   6. Measure the voltage between the VF terminal and the earth terminal while keeping the engine idle revolution when the jump wire is disconnected.<br />
      Specified Value: 2.5 ± 0.7 V

      ![EF-P0124-F2](../../figures/ed-de-a/ef/ef-p0124-f2.png)

#### Reference

1. Prepare an oscilloscope.
2. Connect a jump wire to the test terminal and the earth terminal.
3. Connect a probe to the VF terminal and the earth terminal.
4. Check to see if a signal shown in the graph appears at the terminals while the engine is rotating at 3000 rpm.

   ![DEF00086-00074](../../figures/ed-de-a/ef/def00086-00074.png)

   :::note[NOTE]

   - There are cases where the measurement can not be conducted with a tester having a low reaction speed. Therefore, use a tester having a high reaction speed or oscilloscope.
   - If no voltage appears, check the oxygen sensor unit.

   :::

<!-- -->

2. Check of oxygen sensor

   ![DEF00088-00076](../../figures/ed-de-a/ef/def00088-00076.png)

   1. Warm up the engine completely.
   2. Disconnect the connector of the oxygen sensor.
   3. Connect a voltmeter to the connector terminal of the oxygen sensor.
   4. Hold the engine revolution speed for 2 minutes at about 3000 rpm. At this time, ensure that the reading of the voltmeter registers 0.45 V or more.

      :::note[NOTE]

      - When the oxygen sensor connector has been disconnected, an air-to-fuel mixture ratio of the engine will become rich. The oxygen sensor therefore generates an electromotive force of about 0.45 volts or more.
      - Replace the oxygen sensor with a new part, if the reading will not register 0.45 V or more.
      - If the reading conforms to the specification, proceed to the following procedure.

      :::

      ![DEF00000-00077](../../figures/ed-de-a/ef/def00000-00077.png)

<a id="ef-27"></a>

3. Check of wire harness

   ![DEF00089-00078](../../figures/ed-de-a/ef/def00089-00078.png)

   1. Connect the SST between the ECU connectors and the wire harness connectors. (See page [EF-19](#ef-19).)
   2. Ensure that the voltage between the SST terminals 39 and 15 is the specified value while keeping the engine revolution speed at 3000 rpm.<br />
      Specified Voltage: 0.2 → 1.0 V

      :::note[NOTE]

      - At this stage, remove the jump wire from the test terminal and the earth terminal of the diagnosis connector.

      :::

   3. Perform the procedure given in the table, according to the measurement results.

      <a id="def00090-00000"></a>

      | Measured voltage | Remedy |
      | --- | --- |
      | 0 V | 1) Check the oxygen sensor circuit for open wire or short circuit. |
      | The measured voltage varies mainly within a range under 0.45 V. | Remedy causes for too-lean fuel mixture.<br />• Pressure sensor<br />• Pressure regulator<br />• Fuel line<br />• Fuel filter<br />• Fuel pump<br />• Injector |
      | The measured voltage varies within a range of 0 - 1.0 V, centering around 0.45 V.<br />However, the reaction speed the <!-- sic --> is low.<br />(The pointer of the voltmeter swings less than 8 times within 10 seconds.) | Check the ECU. (Go to page [EF-42](#ef-42), REPLACEMENT OF ECU.) |
      | The measured voltage varies mainly within a range above 0.45 V. | Remedy causes for too-rich fuel mixture.<br />• Pressure sensor<br />• Fuel line<br />• Pressure regulator<br />• Injector |
      | 1.0 V | Remedy causes for too-rich fuel mixture.<br />• Pressure sensor<br />• Fuel line<br />• Pressure regulator<br />• Injector |
      | More than 1.0 V | Check the oxygen sensor circuit for short circuit with other positive line.<br /><br />Repair or replace the wiring harness. |

      :::note[NOTE]

      - If the trouble has not been solved by repairing the wire harness or parts, then, proceed to page [EF-41](#ef-41), Replacement of ECU.

      :::

<a id="ef-28"></a>

### Diagnosis Code No. 31 Pressure Sensor & Circuit

![DEF00098-00085](../../figures/ed-de-a/ef/def00098-00085.png)

**When the signal from the pressure sensor is 4.9 V or more or less than 0.7 V continuously for more than a certain length of time:**

![DEF00099-00086](../../figures/ed-de-a/ef/def00099-00086.png)

1. Check the pressure sensor.

   1. Connect the SST between the ECU connectors and the wire harness connectors.
   2. Ensure that the voltage between the SST terminals 13 and 14 is within the specified value when the ignition switch is turned to the ON position.<br />
      Specified Value: 4.5 - 5.5 V

      :::note[NOTE]

      - If no voltage appears, check the ECU power supply circuit, ECU ground circuit and the wire harness.

      :::

   <a id="ef-29"></a>

   3. Ensure that the voltage between the SST terminals 38 and 14 is within the following specified voltage when the ignition switch is turned to the ON position.

      ![DEF00100-00087](../../figures/ed-de-a/ef/def00100-00087.png)

      | Altitude (From sea level) m | Atmospheric pressure kPa (mmHg) | Voltage V |
      | :---: | :---: | :---: |
      | 0 | 101.3 (760) | 2.43 - 2.87 |
      | 500 | 95.5 (716) | 2.32 - 2.76 |
      | 1000 | 89.9 (674) | 2.21 - 2.66 |
      | 1500 | 84.5 (634) | 2.11 - 2.56 |
      | 2000 | 79.5 (596) | 2.02 - 2.46 |

   4. Ensure that measuring voltage will drops <!-- sic --> when engine starts.

      ![DEF00102-00089](../../figures/ed-de-a/ef/def00102-00089.png)

      :::note[NOTE]

      - If the pipe section of the pressure sensor indicated in the right figure is not clogged and the measured voltage will not drop to the specified value, replace the pressure sensor.
      - If the trouble has not been solved by repairing the wire harness or parts, then proceed to page [EF-42](#ef-42), Replacement of ECU.

      :::

<a id="ef-30"></a>

### Diagnosis Code No. 41 Linear Throttle Sensor & Circuit

![DEF00103-00090](../../figures/ed-de-a/ef/def00103-00090.png)

**When the signal from the throttle sensor is 4.8 V or more or less than 0.2 V continuously for more than a certain length of time after starting:**

![DEF00104-00091](../../figures/ed-de-a/ef/def00104-00091.png)

1. Check to see if the connector is connected properly.
2. Disconnect the connector of the linear throttle sensor. Measure the resistance between the respective terminals.

   | Terminal | Condition | Standard value kΩ |
   | :---: | :--- | :---: |
   | X99 - XT1 | | 2.5 - 6.0 |
   | XT1 - XT0 | Throttle valve fully closed | 0.1 - 1.3 |
   | XT1 - XT0 | Throttle valve fully opened | 1.7 - 4.2 |

3. Connect the SST between the ECU connectors and the wire harness connectors.

   ![DEF00105-00092](../../figures/ed-de-a/ef/def00105-00092.png)

4. Ensure that the voltage between the SST terminals 41 and 14 is within the specified value when the ignition switch is turned ON.

   | Terminal | Condition | Standard value |
   | :---: | :--- | :---: |
   | 41 - 14 | Throttle valve fully opened | 3.2 - 5.0 V |
   | 41 - 14 | Throttle valve fully closed | 0.4 - 0.8 V |

<a id="ef-31"></a>

### Diagnosis Code No. 42 Water Temperature Sensor & Circuit

![DEF00106-00093](../../figures/ed-de-a/ef/def00106-00093.png)

**When the signal from the water temperature sensor is 4.85 V or more or less than 0.15 V continuously for more than a certain length of time:**

![DEF00107-00094](../../figures/ed-de-a/ef/def00107-00094.png)

1. Check to see if the connected properly.
2. Check of wire harness.

   1. Connect the SST between the ECU connectors and the wire harness connectors.
   2. Ensure that the voltage between the SST terminals 62 and 14 is within the specified value when the ignition switch is turned to the ON position.<br />
      Specified Valve: <!-- sic --> 0.2 - 4.8 V<br />
      (Reference: 1.8 - 2.9 V at 20°C)

      :::note[NOTE]

      - If the measured voltage does not conform to the specifications, check the wire harness.
      - If the diagnosis code No. 42 is flashing, most likely it denotes that open wire occurs intermittently or the shielding is poor.

      :::

<a id="ef-32"></a>

3. Check the water temperature sensor unit.

   ![DEF00108-00095](../../figures/ed-de-a/ef/def00108-00095.png)

   1. Turn off the ignition switch.
   2. Disconnect the connector of the water temperature sensor.
   3. Check that the resistance between the terminals X30 and X31 of the water temperature sensor is within the specified range posted in the table.

      | Temperature °C | Resistance kΩ |
      | :---: | :---: |
      | 20 | 2.435 <sup>+ 0.16</sup><sub>- 0.14</sub> |
      | 80 | 0.315 ± 0.01 |
      | 110 | 0.142 ± 0.003 |

      :::note[NOTE]

      - If the trouble has not been solved by repairing the wire harness or parts, proceed to page [EF-42](#ef-42), Replacement of ECU.

      :::

      ![DEF00109-00096](../../figures/ed-de-a/ef/def00109-00096.png)

<a id="ef-33"></a>

### Diagnosis Code No. 43

#### Intake Air Temperature Sensor & Circuit

![DEF00110-00097](../../figures/ed-de-a/ef/def00110-00097.png)

**When the signal from the intake air temperature sensor is 4.85 V or more or less than 0.15 V continuously for more than a certain length of time:**

![DEF00111-00098](../../figures/ed-de-a/ef/def00111-00098.png)

1. Check to see if the wire connectors are connected properly.
2. Turn off the ignition switch.
3. Check of wire harness.
   1. Connect the SST between the ECU connectors and the wire harness connectors.
   2. Ensure that the voltage between the SST terminals 63 and 14 is within the specified value when the ignition switch is turned to the ON position.<br />
      Specified Value: 0.2 - 4.8 V<br />
      (Reference: 1.8 - 2.9 V at 20°C)

   :::note[NOTE]

   - If the measured voltage does not conform to the specifications, check the wire harness.

   :::

<a id="ef-34"></a>

4. Check the intake air temperature sensor unit.

   ![DEF00112-00099](../../figures/ed-de-a/ef/def00112-00099.png)

   1. Turn off the ignition switch.
   2. Disconnect the connector of the water temperature sensor.
   3. Check that the resistance between the terminals X33 and X34 of the intake air temperature sensor is within the specified value.

   <a id="def00113-00000"></a>

   | Temperature °C | Resistance kΩ |
   | :---: | :---: |
   | 80 | 0.322 ± 0.032 |
   | 20 | 2.450 ± 0.24 |
   | -20 | 16.2 ± 1.6 |

   :::note[NOTE]

   - If the trouble has not been solved by repairing the wire harness or parts, proceed to page [EF-42](#ef-42), Replacement of ECU.

   :::

<a id="ef-35"></a>

### Diagnosis Code No. 44

#### Air Conditioner Evaporator Temperature Sensor & Circuit

![DEF00114-00100](../../figures/ed-de-a/ef/def00114-00100.png)

**When the signal from the air conditioner evaporator temperature sensor is 4.85 V or more or less than 0.098 V continuously for more than a certain length of time with the air conditioner switch turned ON:**

![DEF00115-00101](../../figures/ed-de-a/ef/def00115-00101.png)

1. Check to see if the wire harness connectors are connected properly.
2. Turn off the ignition switch.
3. Check of wire harness
   1. Connect the SST between the ECU connectors and the wire harness connectors.
   2. Ensure that the voltage between the SST terminals 59 and 52 is within the specified value when the ignition switch is turned to the ON position.<br />
      Specified Value: 0.1 - 4.8 V<br />
      (Reference: 1.8 - 2.9 V at 20°C)

   :::note[NOTE]

   - If the measured voltage does not conform to the specification, check the wire harness.

   :::

<a id="ef-36"></a>

4. Check the evaporator temperature sensor unit.

   ![DEF00116-00102](../../figures/ed-de-a/ef/def00116-00102.png)

   1. Turn off the ignition switch.
   2. Disconnect the connector of the evaporator temperature sensor.
   3. Check the resistance between the terminals.

   | Temperature °C | Resistance kΩ |
   | :---: | :---: |
   | 25 | 1.500 ± 0.15 |
   | 15 | 2.340 ± 0.23 |
   | 0 | 4.850 ± 0.24 |

   :::note[NOTE]

   - If the measured resistance does not conform to the specification, replace the evaporator temperature sensor.
   - If the trouble has not been solved by repairing the wire harness or parts, then, proceed to page [EF-42](#ef-42), Replacement of ECU.

   :::

   ![DEF00117-00103](../../figures/ed-de-a/ef/def00117-00103.png)

<a id="ef-37"></a>

### Diagnosis Code No. 51

#### Switching Signal Circuit

![DEF00118-00104](../../figures/ed-de-a/ef/def00118-00104.png)

**When one of the following conditions is detected when the terminal T is turned ON: IDL SW OFF, A/C SW ON, neutral start SW ON.**

![DEF00119-00105](../../figures/ed-de-a/ef/def00119-00105.png)

1. Check that the following wire connector or switching circuits are connected properly.
   1. Linear throttle sensor circuit
   2. A/C switch circuit
   3. Neutral start switch circuit of the A/T.

   :::note[NOTE]

   - This code will not be memorized.
   - The diagnosis code will be indicated only when the test terminal is connected with the earth terminal as illustration.

   :::

2. Check of wire harness and switches.
   1. Connector<!-- sic --> the SST between the ECU connectors and the wire harness connectors.
   2. Check the voltage between the SST terminals 56 and 18 when the A/T shift lever is shifted to the P or N position and the ignition switch is turned on.<br />
      Specified Value: 1V or less

      ![DEF00120-00106](../../figures/ed-de-a/ef/def00120-00106.png)

   <a id="ef-38"></a>

   3. Check the voltage between the SST terminals 41 and 14 when the throttle valve is fully opened and the ignition switch is turned on.<br />
      Specified Value: 4.5 - 5.5 V

      ![DEF00121-00107](../../figures/ed-de-a/ef/def00121-00107.png)

   4. Check the voltage between the SST terminals 41 and 14 when the throttle valve is fully closed and the ignition switch is turned on.<br />
      Specified Value: 0.4 - 0.8 V

      ![DEF00122-00108](../../figures/ed-de-a/ef/def00122-00108.png)

   5. Check the voltage between the SST terminals 34 and 18 when the A/C switch is turned on.<br />
      Specified Value: Battery voltage

      ![DEF00123-00109](../../figures/ed-de-a/ef/def00123-00109.png)

   6. Turn off the ignition switch. Then, disconnect the connector of the linear throttle sensor.

      ![DEF00124-00110](../../figures/ed-de-a/ef/def00124-00110.png)

   7. Check the resistance between the terminals XT1 and XT0 of the linear throttle sensor. When the throttle valve is fully opened.<br />
      Specified Value: 1.7 - 4.2 kΩ

   :::note[NOTE]

   - If the trouble has not been solved by repairing the wire harness or parts, then, proceed to page [EF-42](#ef-42), Replacement of ECU.

   :::

<a id="ef-39"></a>

### Diagnosis Code No. 52

#### Vehicle Speed Sensor & Circuit

![DEF00125-00111](../../figures/ed-de-a/ef/def00125-00111.png)

#### Circuit Description

A vehicle speed sensor driven by microcomputer is used. Signal driven by the microcomputer in combination meter are inputted into the EFI ECU, based on the signals from the vehicle speed sensor mounted on the transaxle in the case of other vehicles.The EFI ECU determines the vehicle speed based on the frequency of these pulse signals.

![EF-P0137-F2](../../figures/ed-de-a/ef/ef-p0137-f2.png)

The EFI ECU determines the vehicle speed based on the frequency of these pulse signals.

1. Check to see if the harness are<!-- sic --> connected properly.
2. Turn of<!-- sic --> the ignition switch.
3. Check of wire harness.
   1. Connect the SST between the ECU connectors and the wire harness connector.
   2. Check that the voltage between the SST terminals 30 and 18 is within the following specified value when the vehicle moves and the ignition switch is turned to ON position.<br />
      Specified Value: 0 - 12V for pulse signal

<a id="ef-40"></a>

1. Operation check of speedometer

   1. Run the vehicle.
      Does the speedometer indicate the vehicle speed correctly?

   :::note[NOTE]

   - If the speedometer indication is normal, the speedometer system is functioning normally.

   :::

   - YES → 2
   - NO → Check of vehicle speed sensor circuit and combination meter (Refer to sections HW)

2. Check of input signal to EFI ECU

   1. Set the SST (sub-harness)
   2. Check that the voltage between the SST terminals ㉚ and ⑱ is within the following specified value when the vehicle is moving with the ignition switch turned ON.

      Specified Value:\
      0 ↔ 12 V for pulse signal

   ![EF-P0138-F1](../../figures/ed-de-a/ef/ef-p0138-f1.png)

   - NO → 3
   - YES → Check or replace the engine ECU. (Refer to page [EF-51](#ef-51))

3. Check of speed sensor (reed switch)

   1. Turn OFF the IG switch. Disconnect the SST connector at the ECU side.
   2. Remove the combination meter.
   3. Disconnect the harness from combination meter.
   4. Check the harness and connector for open wire or short
      - SST connector ㉚ - Harness side connector H80 of speed sensor
      - Harness side connector H81 wire of combination meter - harness side connector H80 of speed sensor

      Are the check results for open wire and<!-- sic -->

   ![EF-P0138-F2](../../figures/ed-de-a/ef/ef-p0138-f2.png)

   ![EF-P0138-F3](../../figures/ed-de-a/ef/ef-p0138-f3.png)

   - YES → Replace the combination meter).<!-- sic -->
   - NO → Repair or replace the harness or connector.

<a id="ef-41"></a>

:::note[NOTE]

- If the measured voltage is 0 volt, check that the wire harness or connector is shorted.
- If the measured voltage is still 5 volts, check that the wire harness or connector exhibits open wire.
- If the diagnosis code No. 52 is flashing, most likely it denotes that open wire occurs intermittently or the shielding is poor.
- Check to see if the earth bolt exhibits looseness or corrosion.
- If the trouble has not been solved by repairing the wire harness or parts, then, proceed to page [EF-42](#ef-42), Replacement of ECU.

:::

![DEF00128-00114](../../figures/ed-de-a/ef/def00128-00114.png)

<a id="ef-42"></a>

## Replacement of ECU

### Inspection

:::note[NOTE]

- Even when the replacement of the ECU is required in the previous check, make sure that the ECU malfunction has not been caused by factors other than the ECU by carrying out the following checks. Then, proceed to replace the ECU. [Except for vehicles equipped with an immobilizer system]
- The measurement of voltage should be conducted with all of the connectors connected.

:::

:::caution[CAUTION]

- In cases where the ECU is replaced with a new ECU, be sure to use the master key and connect the test terminal with the earth terminal, to start the engine for the first time. The engine will not start with a key other than the master key.
- In cases where the ECU is replaced with an ECU other than a new one, the engine will not start even if the master key is used.
  For details, refer to the immobilizer manual.

:::

1. Install the SST.
   See page [EF-52](#ef-52), “Preparation of trouble shooting with SST”.

   SST: 09842-97201-000

   ![DEF00135-00120](../../figures/ed-de-a/ef/def00135-00120.png)

2. Measurement of voltage or resistance

   1. Measure the voltage or resistance between respective terminals.
   2. Check to see if the measured voltage or resistance conform to the specifications in accordance with the following “CHARACTERISTICS OF ECU OUTPUT” table.

<a id="ef-43"></a>

### Characteristics of ECU Output

**The following are standard voltages or resistances at ECU.**

<a id="def00136-0000"></a>

<table>
  <thead>
    <tr>
      <th>Item</th>
      <th>Terminal</th>
      <th>Condition</th>
      <th>Standard<br />voltage or resistance</th>
      <th>Remedies</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2">Power supply</td>
      <td>8 – 15</td>
      <td>All times</td>
      <td>Battery voltage</td>
      <td>Check EFI fuse in the relay block.</td>
    </tr>
    <tr>
      <td>10 – 15<br />9 – 15</td>
      <td>Ignition switch is turned on.</td>
      <td>Battery voltage</td>
      <td>Check main relay in the relay block.</td>
    </tr>
    <tr>
      <td>Earth group</td>
      <td>15<br />14<br />18</td>
      <td>All time</td>
      <td>1 Ω or less</td>
      <td>Check earth of wiring harness.</td>
    </tr>
    <tr>
      <td rowspan="2">Pressure sensor</td>
      <td>13 – 14</td>
      <td>Ignition switch is turned on.</td>
      <td>4.5 – 5.5 V</td>
      <td>Check ECU power supply.</td>
    </tr>
    <tr>
      <td>38 – 14</td>
      <td>Ignition switch is turned on.<br />Atmospheric pressure is 101 kPa.</td>
      <td>3.3 – 4.0 V</td>
      <td>Check pressure sensor.</td>
    </tr>
    <tr>
      <td>Water temp. sensor</td>
      <td>62 – 14</td>
      <td>When ignition switch is turned on. (Cooling water temperature is 80 - 90°C after engine has fully warmed up)</td>
      <td>0.2 – 4.8 V<br />(0.4 – 0.65 V)</td>
      <td>Check cooling water temperature sensor.</td>
    </tr>
    <tr>
      <td>Intake air temp. sensor</td>
      <td>63 – 14</td>
      <td>Ignition switch is turned on.<br />(Air temperature is 20°C)</td>
      <td>0.2 – 4.8 V<br />(1.8 – 2.9 V)</td>
      <td>Check air temp. sensor.</td>
    </tr>
    <tr>
      <td>Oxygen sensor</td>
      <td>39 – 15</td>
      <td>While engine speed is being kept at 3000 rpm with engine fully warmed up.</td>
      <td>Voltage varies within a range of 0.2 – 1.0 V</td>
      <td>Check oxygen sensor.</td>
    </tr>
    <tr>
      <td>Cam angle sensor</td>
      <td>36 – 60</td>
      <td>While the engine is being cranked by the starter motor.</td>
      <td>3 – 6 V (AC range)</td>
      <td>Check cam angle sensor.</td>
    </tr>
    <tr>
      <td rowspan="2">Linear throttle sensor</td>
      <td rowspan="2">41 – 14</td>
      <td>Ignition switch is turned on.<br />Throttle valve is fully closed.</td>
      <td>0.4 – 0.8 V</td>
      <td rowspan="2">Check throttle position sensor.</td>
    </tr>
    <tr>
      <td>Ignition switch is turned on.<br />Throttle valve is fully opened.</td>
      <td>3.5 – 5.0 V</td>
    </tr>
    <tr>
      <td>Vehicle speed sensor</td>
      <td>30 – 14</td>
      <td>Ignition switch is turned on.<br />When vehicle is moved.<br />(Measured voltage changes 4 times for movement of 1.6 m)</td>
      <td>Change in voltage between 0 V or less and apporox.<!-- sic --> 12 V</td>
      <td>Check speed sensor.</td>
    </tr>
    <tr>
      <td>Ignition coil drive</td>
      <td>46 – 14<br />68 – 14<br />67 – 14</td>
      <td>While the engine is being cranked by the starter motor.</td>
      <td>0.1 - 0.3 V (AC range)</td>
      <td>Check ignition coil.</td>
    </tr>
    <tr>
      <td>Injector drive</td>
      <td>47 – 18<br />21 – 18<br />20 – 18</td>
      <td>Ignition switch is turned on.</td>
      <td>Approx. battery voltage</td>
      <td>Check injector(s).</td>
    </tr>
    <tr>
      <td>Fuel pump drive</td>
      <td>6 – 18<br />27 – 18</td>
      <td>Ignition switch is turned on.</td>
      <td>Voltage is 1 V or less for two second after ignition switch has been turned on. Then, voltage becomes battery voltage.</td>
      <td>Check fuel pump relay<br />The terminal 6 is for immobilizer system.</td>
    </tr>
    <tr>
      <td>VF monitor</td>
      <td>54 – 14</td>
      <td>While engine speed is being kept at the idling revolution with engine fully warmed up.</td>
      <td>1.8 – 3.2 V</td>
      <td>Check oxygen sensor.</td>
    </tr>
  </tbody>
</table>

<a id="ef-44"></a>

<table>
  <thead>
    <tr>
      <th>Item</th>
      <th>Terminal</th>
      <th>Condition</th>
      <th>Standard<br />voltage or resistance</th>
      <th>Remedies</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Knock sensor signal</td>
      <td>64 – 15</td>
      <td>Engine is running at 3000 rpm. (Racing condition)</td>
      <td>Approx. 2 V</td>
      <td>Check wire harness or knock sensor.</td>
    </tr>
    <tr>
      <td rowspan="11">Electrical load</td>
      <td>32 – 18</td>
      <td>Tail lamp switch is turned on.</td>
      <td>Approx. battery voltage</td>
      <td>Check tail lamp fuse or switch.</td>
    </tr>
    <tr>
      <td>57 – 18</td>
      <td>Ignition switch is turned on and defogger switch is turned on.</td>
      <td>Approx. battery voltage</td>
      <td>Check defogger fuse or switch.</td>
    </tr>
    <tr>
      <td>55 – 18</td>
      <td>Ignition switch is turned on and heater blower switch is turned on.</td>
      <td>1 V or less</td>
      <td>Check heater blower switch.</td>
    </tr>
    <tr>
      <td rowspan="2">34 – 18</td>
      <td>Ignition switch is turned on, heater blower switch turned off and A/C switch is turned on.</td>
      <td>Approx. battery voltage</td>
      <td>Check wire harness or A/C switch.</td>
    </tr>
    <tr>
      <td>Ignition switch is turned on, heater blower switch turned on and A/C switch is turned on.</td>
      <td>1 V or less</td>
      <td>Replace ECU.</td>
    </tr>
    <tr>
      <td rowspan="2">56 – 18</td>
      <td>Engine is running and A/T shift lever is in N or P range.</td>
      <td>1 V or less</td>
      <td>Check wire harness or.<!-- sic --></td>
    </tr>
    <tr>
      <td>Engine is running and A/T shift lever is in D range.</td>
      <td>Approx. battery voltage</td>
      <td>Replace ECU.</td>
    </tr>
    <tr>
      <td rowspan="2">65 – 18</td>
      <td>Engine is running and steering wheel is neutral position</td>
      <td>Approx. battery voltage</td>
      <td>Replace ECU.</td>
    </tr>
    <tr>
      <td>Engine is running and steering wheel is turned to the right or left fully.</td>
      <td>1 V or less</td>
      <td>Check wire harness or P/S oil pressure switch</td>
    </tr>
    <tr>
      <td rowspan="2">28 – 18</td>
      <td>Engine is running and radiator fun<!-- sic --> motor is operated.</td>
      <td>1 V or less</td>
      <td>Check wire harness or fun<!-- sic --> motor and relay.</td>
    </tr>
    <tr>
      <td>Engine is running and radiator fun<!-- sic --> motor is not operated.</td>
      <td>Approx. battery voltage</td>
      <td>Replace ECU.</td>
    </tr>
    <tr>
      <td rowspan="2">Tachometer signal</td>
      <td rowspan="2">29 – 15</td>
      <td>Ignition switch is turned on.</td>
      <td>0.1 V or less</td>
      <td>Check tachometer.</td>
    </tr>
    <tr>
      <td>Engine is running at idling speed.</td>
      <td>Approx. 6 V<br />(AC range)</td>
      <td>Replace ECU.</td>
    </tr>
    <tr>
      <td>Automatic transmission signal</td>
      <td>56 – Body earth</td>
      <td>When A/T shift lever is in P or N range.</td>
      <td>1 Ω or less</td>
      <td>Check wire harness.</td>
    </tr>
    <tr>
      <td>Evaporator temperature sensor</td>
      <td>59 – 52</td>
      <td>Ignition switch is turned on.</td>
      <td>0.1 V – 4.8 V</td>
      <td>Check evaporator temperature sensor.</td>
    </tr>
  </tbody>
</table>

#### After Completion of the Inspection

1. Disconnect the ground cable terminal from negative (-) terminal of the battery.
2. Remove the SST by disconnecting its connectors from the EFI ECU and wire harness connectors.
3. Connect the wire harness connectors to the EFI ECU connectors.
4. Reconnect the ground terminal to the battery.

<a id="ef-45"></a>

### ECU Replacement

1. Disconnect the ground cable terminal from the negative (-) terminal of the battery.

   ![DEF00138-00121](../../figures/ed-de-a/ef/def00138-00121.png)

2. Remove the glove compartment subassembly.
3. Disconnect the wire harness connectors from the EFI ECU.

   ![DEF00139-00122](../../figures/ed-de-a/ef/def00139-00122.png)

4. Remove the ECU by removing the attaching bolts and nuts.
5. Install a new EFI ECU.

   :::caution[CAUTION]

   - Never touch the bracket screws mounted on the ECU proper. This tampering will cause an ECU malfunction.

   :::

6. Connect the wire harness connectors to the EFI ECU.
7. Install the computer cover to the EFI ECU bracket.
8. Connect the ground cable terminal to the negative (-) terminal of the battery.

<a id="ef-46"></a>

## Inspection of Rotary ISC System

### Wiring Diagram

![DEF00141-00123](../../figures/ed-de-a/ef/def00141-00123.png)

### ISC System Basic Inspection

1. Ensure that the engine revolution speed is high during the cold period. Also, ensure that the engine revolution speed drops as the engine warms up and that the idle speed is maintained.

   Specified Value:\
   850 rpm (A/T & M/T)... ED series

   ![DEF00142-00124](../../figures/ed-de-a/ef/def00142-00124.png)

2. After the engine has warmed up completely, disconnect the connector of the ISC valve. At this time, ensure that the idle speed rises. (This confirmation should be conducted with no load, such as air conditioner and electric load, applied.)

   Specified Value: idle → 1600 rpm

:::note[NOTE]

- The above inspection should be conducted only when the engine coolant temperature is above 80°C.

:::

<a id="ef-47"></a>

3. Turn OFF the ignition switch.

   ![DEF00144-00125](../../figures/ed-de-a/ef/def00144-00125.png)

4. Connect the SST between the EFI ECU terminals and the wire harness terminals.
5. Start the engine.
6. Measure the voltage between the SST terminals 45 and 15.

   :::note[NOTE]

   - Ensure that the measured voltage is stabilized at a certain level according to the warming-up state.

   :::

### ISC Idle-Up System Inspection

![DEF00145-00126](../../figures/ed-de-a/ef/def00145-00126.png)

1. Warm up the engine completely.
2. Turn OFF The ignition switch.
3. Connect the SST between the EFI terminals and the wire harness terminals.
4. Start the engine.
5. Measure the voltage between the SST terminals 34, 55 and 18 and measure the idling speed when the A/C switch is in the following condition while heater blower is being turned on.

   ■ ED series.

   <table>
   <thead>
   <tr>
   <th></th>
   <th colspan="2">Voltage V</th>
   <th colspan="2">Revolution speed rpm</th>
   </tr>
   <tr>
   <th>A/C switch</th>
   <th>OFF</th>
   <th>ON</th>
   <th>OFF</th>
   <th>ON</th>
   </tr>
   </thead>
   <tbody>
   <tr>
   <td>M/T</td>
   <td>0.5 or less</td>
   <td>Battery voltage</td>
   <td>850</td>
   <td>950</td>
   </tr>
   <tr>
   <td>A/T</td>
   <td>↑</td>
   <td>↑</td>
   <td>850</td>
   <td>900</td>
   </tr>
   </tbody>
   </table>

   ![DEF00146-00127](../../figures/ed-de-a/ef/def00146-00127.png)

   ![DEF00000-00128](../../figures/ed-de-a/ef/def00000-00128.png)

6. Measure the voltage between the SST terminals 56 and 18 when the neutral start switch is in the following condition.

   Specified Value: P or N range : 0.5 V or less<br />
   Other than P and N ranges : Battery voltage

   ![DEF00146-00129](../../figures/ed-de-a/ef/def00146-00129.png)

   :::note[NOTE]

   - Make sure that the idle speed will not change when the shift lever is shifted to a position other than the P and N ranges.

   :::

<a id="ef-48"></a>

7. Measure the voltage between the SST terminals 65 and 18 and measure the idling revolution when the steering wheel is neutral and turned to the right or left fully.

   <table>
   <thead>
   <tr>
   <th></th>
   <th colspan="2">Voltage V</th>
   <th colspan="2">Revolution speed</th>
   </tr>
   <tr>
   <th>Oil pressure SW</th>
   <th>OFF</th>
   <th>ON</th>
   <th>OFF</th>
   <th>ON</th>
   </tr>
   </thead>
   <tbody>
   <tr>
   <td>A/T &amp; M/T</td>
   <td>Battery voltage</td>
   <td>0.5 or less</td>
   <td>850</td>
   <td>—</td>
   </tr>
   </tbody>
   </table>

   ![DEF00147-00130](../../figures/ed-de-a/ef/def00147-00130.png)

8. Measure the voltage between the SST terminals 28 and 18 when the radiator fan motor is following.

   Specified Value:<br />
   Radiator fan OFF&emsp;Battery voltage<br />
   Radiator fan ON&emsp;0.5 V or less

   ![DEF00148-00131](../../figures/ed-de-a/ef/def00148-00131.png)

9. Turn OFF the Ignition switch and then turn it to the ON position.

   ![DEF00149-00132](../../figures/ed-de-a/ef/def00149-00132.png)

10. Measure the voltage between the SST terminals 57 and 18 when the defogger switch is following.

    Specified Value:<br />
    Defogger switch OFF&emsp;0.5 V or less<br />
    Defogger switch ON&emsp;Battery voltage

11. Measure the voltage between the SST terminals 32 and 18 when the tail lamp switch is following.

    Specified Value:<br />
    Tail lamp switch OFF&emsp;0.5 V or less<br />
    Tail lamp switch ON&emsp;Battery voltage

    ![DEF00150-00133](../../figures/ed-de-a/ef/def00150-00133.png)

    ![DEF00151-00134](../../figures/ed-de-a/ef/def00151-00134.png)

    :::note[NOTE]

    - If the voltage and idle revolution will not conform to the specified value, replace the ISC valve.

    :::

    :::note[NOTE]

    - The ISC valve incorporates an IC circuit, thereby converting the DUTY signal from the ECU into a driving circuit. Therefore, the check of coil resistance and unit check of operation cannot be carried out.
    - Never connect the battery (+) B terminal to the terminals XU1 and XU2 nor connect an insulator resistance meter between the respective terminals of XU1 through XU2, for it would damage the inner circuit.

    :::

<a id="ef-49"></a>

## Inspection of Fuel System

### Wiring Diagram

![DEF00152-00135](../../figures/ed-de-a/ef/def00152-00135.png)

### Inspection of Fuel Pump Operation

![DEF00153-00136](../../figures/ed-de-a/ef/def00153-00136.png)

1. Check to see if the wire harness connectors are connected properly.
2. Check that you can hear fuel pump operating sound for 8 seconds when the ignition switch is turned on while connecting the terminals with a jump wire as indicated in the illustration.
3. If not, check the wire harness.

   ![DEF00154-00137](../../figures/ed-de-a/ef/def00154-00137.png)

   1. Turn off the ignition switch.
   2. Connect the SST between the ECU connectors and the wire harness connectors.
   3. Check that the voltage between the SST terminals 27 and 18 is within the following specified value when the ignition switch is turned to ON position.

      <a id="ef-50"></a>

      Specified Value:<br />
      2 V or less (For 8 seconds with IG ON)<br />
      Battery voltage (8 seconds after IG has been turned ON)

      ![DEF00155-00138](../../figures/ed-de-a/ef/def00155-00138.png)

### Fuel Tank

![DEF00156-00139](../../figures/ed-de-a/ef/def00156-00139.png)

#### Unit Inspection

1. Check the fuel tank for deformation, cracks or fuel leakage.
2. Check the filler neck for damage or fuel leakage.
3. Check to see if the hose and tube connections are installed as shown in the right figure.
4. Check to see if the fuel tank cap and gasket exhibit damage.

   ![DEF00157-00140](../../figures/ed-de-a/ef/def00157-00140.png)

   :::note[NOTE]

   - If the fuel tank and its related parts exhibit any defect, repair or replace the fuel tank.
   - Replace the gasket if it is damaged. Also, replace the fuel tank cap if it exhibits damage.

   :::

### Fuel Pump

![DEF00158-00141](../../figures/ed-de-a/ef/def00158-00141.png)

#### Removal

1. Disconnect the battery ground cable from the negative (-) terminal of the battery.
2. Remove the fuel tank.<br />
   Refer to the BO section of the service manual.

   :::warning[WARNING]

   - Never allow any fire to be brought near the working site.

   :::

3. Remove the fuel pump assembly.

#### Unit Inspection

![DEF00159-00142](../../figures/ed-de-a/ef/def00159-00142.png)

Measure the resistance across the terminals of the fuel pump.

Specified Value: 0.2 - 3.0 Ω

<a id="ef-51"></a>

#### Installation

![DEF00160-00143](../../figures/ed-de-a/ef/def00160-00143.png)

1. Install a new fuel pump assembly to the fuel tank with a new gasket.
2. Tighten the attaching bolts.

   Tightening Torque: 2.5 - 5.0 N·m

3. Install the fuel tank and its related parts to the body.<br />
   Refer to the BO section of the service manual.

   :::note[NOTE]

   - Perform the installation, while aligning the hole of he<!-- sic --> bracket with the protruding section of the pump and the bracket with the mating mark on the fuel tank.

   :::

## Trouble Shooting According to Malfunction Phenomena

### Description

This section describes the checking procedure for cases where no abnormality code of diagnosis is indicated, but the vehicle is encountered with a malfunction.

In the trouble shooting according to malfunction phenomena, first arrange in order the contents of diagnosis through inquiries, basic checks and ECU circuit checks. Next, narrow down possible causes, referring to the table showing possible causes according to malfunction phenomena. Then, determine the priority of checks.

At this time, perform the trouble shooting progressively according to the systems and parts, referring to the table below.

:::caution[CAUTION]

- When checking each component, be sure to also check the harnesses and connectors connected to the component.

:::

<a id="ef-52"></a>

### Table Showing Possible Causes According to Malfunction Phenomena

<a id="def00162-00000"></a>

<table>
<thead>
<tr>
<th colspan="2">Malfunction phenomena</th>
<th colspan="4">Poor starting</th>
<th colspan="5">Unstable idling</th>
<th colspan="4">Engine stalling</th>
<th colspan="5">Poor running</th>
</tr>
<tr>
<th colspan="2">Possible malfunctioning component</th>
<th rowspan="2">No initial combustion takes place.</th>
<th rowspan="2">Although initial combustion takes place, combustion is not complete.</th>
<th rowspan="2">Hard starting (during cold period)</th>
<th rowspan="2">Hard starting (during hot period)</th>
<th rowspan="2">Fast idle is not effective.</th>
<th rowspan="2">Idle revolution speed is too low.</th>
<th rowspan="2">Idle revolution speed is too high.</th>
<th rowspan="2">Unstable idling</th>
<th rowspan="2">Hunting during idling</th>
<th rowspan="2">Engine stalls when accelerator pedal is depressed.</th>
<th rowspan="2">Engine stalls when accelerator pedal is released.</th>
<th rowspan="2">Engine stalls during idling.</th>
<th rowspan="2">Engine stalls when A/C switch is turned on.</th>
<th rowspan="2">Hesitation during acceleration period</th>
<th rowspan="2">Hunting during running</th>
<th rowspan="2">Lack of output</th>
<th rowspan="2">Knocking</th>
<th rowspan="2">Back fire/After fire</th>
</tr>
<tr>
<th>System</th>
<th>Part</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="11">Control system</td>
<td>Pressure sensor</td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
</tr>
<tr>
<td>Coolant temperature sensor</td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
</tr>
<tr>
<td>Intake air temperature sensor</td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Linear throttle sensor</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
</tr>
<tr>
<td>Air conditioner switch</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Vehicle speed sensor</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Oxygen sensor</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Variable resister sensor<!-- sic --></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Neutral start switch</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Electrical load switch<br />(defogger, heater blower,<br />tail lamp P/S oil pressure)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Cam angle sensor</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td rowspan="4">Fuel system</td>
<td>Fuel pump</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Pressure regulator</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td>●</td>
</tr>
<tr>
<td>Fuel filter/Fuel line</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Injector</td>
<td>●</td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td>●</td>
</tr>
<tr>
<td rowspan="4">Ignition system</td>
<td>IG coil</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td>●</td>
</tr>
<tr>
<td>Spark plug</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
</tr>
<tr>
<td>Ignition timing</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td>●</td>
</tr>
<tr>
<td>Knock sensor</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td>●</td>
<td></td>
</tr>
<tr>
<td rowspan="3">Air intake system</td>
<td>Rotary ISC valve</td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Throttle valve</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Hose, etc., disconnected</td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td>●</td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td rowspan="5">Power supply system</td>
<td>ECU power supply circuit</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>IG switch</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Fuel pump relay</td>
<td>●</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Main relay</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Inertia sensor</td>
<td>●</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

<a id="ef-53"></a>

## SSTs (Special Service Tools)

<a id="def00163-00144"></a>

| Shape | Parts number & Name | Purpose | See page |
| --- | --- | --- | --- |
| ![DEF00163-00144-R2C1](../../figures/ed-de-a/ef/def00163-00144-r2c1.png) | 09268-87701-000<br /><br />EFI fuel pressure gauge | Inspection of fuel pressure | [EF-11](#ef-11) |
| ![DEF00163-00144-R3C1](../../figures/ed-de-a/ef/def00163-00144-r3c1.png) | 09842-30070-000<br /><br />EFI inspection wire | Inspection of fuel injector | [EF-12](#ef-12) |
| ![DEF00163-00144-R4C1](../../figures/ed-de-a/ef/def00163-00144-r4c1.png) | 09268-87702-000<br /><br />Inspection measuring tool set | Inspection of fuel pressure<br />Inspection of fuel injector | [EF-11](#ef-11) |
| ![DEF00163-00144-R5C1](../../figures/ed-de-a/ef/def00163-00144-r5c1.png) | 09842-97201-000<br />EFI computer check sub-harness | Inspection of computer input/output voltage | [EF-21](#ef-21) |
| ![DEF00163-00144-R6C1](../../figures/ed-de-a/ef/def00163-00144-r6c1.png) | 09991-87210-000<br />Engine control system inspection sub harness | Shorting terminal T | [EF-4](#ef-4) |

## Tightening Torque

<a id="def00164-00000"></a>

<table>
<thead>
<tr>
<th rowspan="2">Tightening components</th>
<th colspan="2">Tightening torque</th>
<th rowspan="2">Remarks</th>
</tr>
<tr>
<th>N·m</th>
<th>kgf-m</th>
</tr>
</thead>
<tbody>
<tr>
<td>Cylinder head x Spark plug</td>
<td>14.5 - 20.5</td>
<td>1.5 - 2.1</td>
<td></td>
</tr>
<tr>
<td>Cylinder head x Water temperature sensor</td>
<td>19.0 - 29.0</td>
<td>2.0 - 3.0</td>
<td></td>
</tr>
<tr>
<td>Cylinder head x Cam angle sensor</td>
<td>6.4 - 9.6</td>
<td>0.64 - 0.96</td>
<td></td>
</tr>
<tr>
<td>Surge tank x Throttle body</td>
<td>6.4 - 9.6</td>
<td>0.6 - 0.9</td>
<td></td>
</tr>
<tr>
<td>Cylinder head x Delivery pipe</td>
<td>15.2 - 22.8</td>
<td>1.6 - 2.3</td>
<td></td>
</tr>
<tr>
<td>Exhaust manifold x Oxygen sensor</td>
<td>29.0 - 39.0</td>
<td>3.0 - 4.0</td>
<td></td>
</tr>
<tr>
<td>Cylinder block x Knock sensor</td>
<td>29.4 - 58.8</td>
<td>3.0 - 6.0</td>
<td>Never use an air impact wrench.</td>
</tr>
<tr>
<td>Intake manifold x Intake air temp sensor</td>
<td>15.7 - 23.5</td>
<td>1.6 - 2.4</td>
<td>Never use an air impact wrench.</td>
</tr>
<tr>
<td>Fuel pump x Fuel tank</td>
<td>2.5 - 5.0</td>
<td>0.25 - 0.50</td>
<td></td>
</tr>
</tbody>
</table>
