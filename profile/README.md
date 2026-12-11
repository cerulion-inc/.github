# Cerulion

Cerulion turns any software team into a robotics team.

Cerulion is a commercial cross-robot developer platform. If you sell inspection software for drones or 360 cameras, start with [one ground robot inspection route](https://cerulion.com/use-cases/site-inspection) your existing team can build.

- [Try the open-source runtime](https://github.com/cerulion-inc/cerulion). [Install v2.1.0](https://github.com/cerulion-inc/cerulion#install) or read the [robot recording guides](https://cerulion.com/guides). The packaged recording and replay trial needs a free account. The ROS 2 Jazzy trial needs no account.
- [Scope your robot workflow](https://cerulion.com/demo?src=github). Bring one workflow and a target robot to a 30-minute call with the founders.

## The platform

| Module | What it does |
| --- | --- |
| [Cerulion Runtime](https://github.com/cerulion-inc/cerulion) | Open-source Rust edge runtime for robot workflows. [v2.1.0](https://github.com/cerulion-inc/cerulion/releases/tag/v2.1.0) requires Rust 1.95+ to build from source. The runtime is available under AGPL-3.0-only or a [commercial license](https://github.com/cerulion-inc/cerulion/blob/v2.1.0/docs/legal/COMMERCIAL.md). |
| Cerulion Studio | Proprietary desktop editor for authoring robot workflows. |
| Flashback | Runtime feature that saves a bounded MCAP window on an enabled fault trigger or on request. |
| Hindsight | Uses heuristics to detect anomalies and produces MCAP debriefs with topic and timestamp citations via local MCP. |
| Adapters | Connect a workflow to a robot's interface. Confirm availability for the target robot during scoping. |

## Robot and ROS 2 status

| Target | Status |
| --- | --- |
| ROS 2 Jazzy on Linux | Validated via `rmw_cerulion`. [MoveIt 2 runs in nightly CI](https://github.com/cerulion-inc/cerulion/actions/workflows/moveit-hero.yml). |
| Unitree Go2 | [Public runtime example](https://github.com/cerulion-inc/cerulion/tree/main/examples/go2) with velocity request clamping. The motion path has not been validated on a robot. |
| Adapter scoping only | Spot, MiR250, UR10e, and custom OEM hardware are scoping targets. The public runtime ships no ready-to-use adapters for them. |

[Check robot and ROS 2 compatibility](https://cerulion.com/compatibility). [Explore use cases](https://cerulion.com/use-cases) for site inspection, industrial manipulation, mobile fleets, and field service.

## Runtime benchmark

On one Linux x86-64 desktop in Sep 2026, the 1 MiB median round-trip latency at 100 Hz was **4.08 µs** on Cerulion multi-process (two workers, one crossing, recording on) and **10,952 µs** on ROS 2 Jazzy defaults (`rmw_fastrtps_cpp`, three processes, two crossings). The ROS 2 round trip exceeded the send interval, so requests overlapped.

[Compare the benchmark lanes and methodology](https://cerulion.com/benchmarks). The [frozen evidence package](https://github.com/cerulion-inc/cerulion/tree/3a92258c7652a0d631c81338e5b1ed2e581d5e66/docs/benchmarks/results/8a84baf25d5d1710-2026-09-16-fixed100-heroes) has the two measured builds and the `Cerulion split` and `stock ROS 2` rows.

## Commercial deployment

A paid 4-week validation sprint checks one workflow on a compatible robot. After validation, Site Platform covers direct deployment. Enterprise Distribution is for OEM and channel deployments. The [commercial runtime license](https://github.com/cerulion-inc/cerulion/blob/v2.1.0/docs/legal/COMMERCIAL.md) is available separately.

## Company

[Cerulion, Inc.](https://cerulion.com) is based in San Jose, California. Raveen Kariyawasam and Lakshay Sharma are the co-founders. Backed by Y Combinator (YC S24). Cerulion is an independent software company; robot names identify compatible or scoping-target hardware.
