# ICSNPP: Zeek parsers for industrial control protocols (INL and CISA)

**What it is:** a family of plugins that teach Zeek (the network sensor from [Lab 5](../labs/05-network-sensor-zeek-suricata.md)) to understand the protocols factories, power grids and buildings speak: BACnet, DNP3, Modbus, EtherNet/IP, S7comm, OPC UA, Profinet, synchrophasor (C37.118) and more. [KNOWN: ICSNPP README]
**Repos:** umbrella at https://github.com/cisagov/ICSNPP, pinned at `fa588d7b04f308b032b387140d9c30da063ca38a` (2026-11-10); example parser https://github.com/cisagov/icsnpp-modbus at `6dd3dab173169e454a73925d0426d3c019104852` (2026-10-17). 210 stars on the umbrella.
**License:** BSD-3-Clause, copyright Battelle Energy Alliance (INL's operator). [KNOWN: ICSNPP README]
**Level:** intermediate. **Mac fit:** runs wherever Zeek runs; the official Zeek Docker image has arm64 builds (see [tools/](../tools/README.md)). **Lanes:** cyber, infrastructure.

## Why it's special

Normal network tools see ICS traffic as "TCP port 502, some bytes". ICSNPP turns it into logs like "this HMI wrote value X to register Y on that controller". That's the difference between noticing traffic and noticing an attack on a physical process. It connects directly to the [Ukraine grid incident](../incidents/ukraine-grid-2015.md) and ORNL's grid work in [real-world/](../real-world/README.md). [INFERRED]

## How it works (the mechanism)

There are two kinds of package: [KNOWN: repo trees at the pinned commits]

- **Script extensions** (Modbus, DNP3): Zeek already parses these protocols. The package is pure Zeek script (`scripts/main.zeek`, `consts.zeek`) that hooks Zeek's existing events and writes richer logs, such as `modbus_detailed.log` and `modbus_read_write_multiple_registers.log`.
- **Full parsers** (BACnet and others): a compiled Zeek plugin. The protocol grammar is written in BinPAC (`bacnet-protocol.pac`), compiled to C++ (`BACNET.cc`), and a signature file (`dpd.sig`) lets Zeek spot the protocol even on unusual ports.

Each package has a `testing/` folder with sample pcaps (for example `modbus_example.pcap`) and the exact logs Zeek should produce from them. That's a free, legal lab dataset. [KNOWN]

## What you learn

- How a network sensor is extended for a new protocol.
- What normal Modbus looks like (reads and writes to coils and registers), so you can reason about abnormal.
- How a project tests itself: replay a pcap, compare logs to a saved baseline (Zeek's `btest` tool).

## Try it

1. In your Zeek container or VM: `zkg refresh && zkg install icsnpp-modbus` (zkg is Zeek's package manager). [KNOWN: package README]
2. Run Zeek on the package's own sample: `git clone https://github.com/cisagov/icsnpp-modbus.git`, then `zeek -Cr icsnpp-modbus/testing/traces/modbus_example.pcap icsnpp-modbus` and open `modbus_detailed.log`. The README says `tests/traces/`, but at the pinned commit the folder is `testing/traces/`. [KNOWN: README vs repo tree]
3. Compare your logs to `testing/baseline/analyzer.basic/`. Same? Then you've reproduced their test.
4. Write a Sigma or Zeek notice rule that fires on any Modbus *write* (function codes 5, 6, 15, 16). Explain why writes matter more than reads.

## Watch out

- Only capture traffic on your own lab network. Never sniff a real plant, school or workplace network.
- The full-parser plugins need compiling against your Zeek version; start with the Modbus script package.

## Sources

- https://github.com/cisagov/ICSNPP
- https://github.com/cisagov/icsnpp-modbus
- https://github.com/cisagov/icsnpp-bacnet
