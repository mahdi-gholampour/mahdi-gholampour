# Design notes

## One simulated shift

Each register snapshot describes a completed 60-second interval, not an instantaneous state sample. The fictional product has a fixed ideal cycle of two seconds. Sequence 1 starts with known zero cumulative part/reject counters. Thirty intervals are expected; 3 minutes are outside the production schedule, 6 are scheduled stops, and 21 are running. The demonstration uses cumulative unsigned counts and an explicit quality flag, not fabricated real sensor readings.

## Register contract

All fields are 16-bit unsigned, big-endian network order; cumulative counts occupy two registers.

| Zero-based register | Meaning |
| --- | --- |
| 0 | Sequence, 1–30 |
| 1 | Interval duration, seconds (60) |
| 2 | State (0 not scheduled, 1 running, 2 mechanical stop, 3 material stop) |
| 3–4 | Cumulative total count, high / low |
| 5–6 | Cumulative reject count, high / low |
| 7 | Fictional temperature in tenths of °C |
| 8 | Data quality (1 valid, 0 invalid) |

The local simulator returns an immutable register snapshot per request. The client verifies MBAP protocol ID, length, transaction and unit identity, FC04 and payload length. Unsupported write requests are rejected. Only the local simulator and read path are exercised. See [Modbus Organization's protocol introduction](https://www.modbus.org/introduction-to-modbus) and [application protocol specification](https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf), section 6.4.

## Historian and failure boundaries

SQLite stores one row per sequence, in one database per shift. Exact replay is idempotent; conflicting replay raises. Aggregation requires the complete ordered sequence, good data-quality flags and nondecreasing counters. Counts during a non-running interval, rejects greater than new parts, and above-ideal capacity invalidate the report instead of being clipped. Missing intervals are not reconstructed from adjacent counter values. This avoids assigning production or downtime to an unknown state.

## OEE and loss accounting

Availability = running / planned seconds. Performance = total parts × ideal cycle / running seconds. Quality = good / total parts. OEE = good parts × ideal cycle / planned seconds. For valid nonzero denominators, the factor product agrees with direct OEE. No planned time means no KPI. An entirely stopped scheduled shift has zero OEE; unavailable ratios are null.

Mechanical and material stops account for scheduled downtime; speed loss is run time minus ideal time for all parts; reject loss is rejected parts multiplied by ideal cycle. These losses plus fully productive seconds reconcile to planned production time. See [OEE calculation definitions](https://www.oee.com/calculating-oee/).

No control loop, live SCADA integration, real shift schedule, cross-product aggregation, full protocol conformance, authentication/TLS, or production performance is established. Loopback-only simulation is intentional.
